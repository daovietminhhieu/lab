from flask import Blueprint, jsonify, request
from config import get_sqlserver_connection, get_mysql_connection
router=Blueprint("router", __name__)

@router.route("/api/departments")
def get_departments():
    sql = get_sqlserver_connection()
    cursor = sql.cursor()
    cursor.execute("""
        SELECT DepartmentID, DepartmentName
        FROM Departments
        ORDER BY DepartmentName
    """)
    rows = [
        {"DepartmentID": r[0], "DepartmentName":r[1]}
        for r in cursor.fetchall()
    ]
    return jsonify(rows)

@router.route("/api/positions")
def get_positions():
    sql=get_sqlserver_connection()
    cur=sql.cursor()
    cur.execute("""
        SELECT PositionID, PositionName
        FROM Positions
        ORDER BY PositionName
    """)
    rows = [
        {"PositionID": r[0], "PositionName":r[1]}
        for r in cur.fetchall()
    ]
    return jsonify(rows)

@router.route("/api/employees")
def get_employees():
    sql=get_sqlserver_connection()
    cur=sql.cursor()
    cur.execute("""
        SELECT e.EmployeeID, e.FullName, d.DepartmentName, p.PositionName
        FROM Employees e
        LEFT JOIN Departments d ON e.DepartmentID = d.DepartmentID
        LEFT JOIN Positions p ON e.PositionID = p.PositionID
        ORDER BY e.EmployeeID
    """)
    rows = []
    for r in cur.fetchall():
        rows.append({
            "EmployeeID": r[0],
            "FullName": r[1],
            "Department": r[2],
            "Position": r[3]
        })
    return jsonify(rows)

@router.route("/api/employees/<int:employee_id>")
def get_employee_detail(employee_id):

    sql = get_sqlserver_connection()
    cur = sql.cursor()

    cur.execute("""
        SELECT 
            e.EmployeeID,
            e.FullName,
            e.Email,
            e.DateOfBirth,
            e.Gender,
            e.PhoneNumber,
            e.HireDate,
            e.Status,
            e.DepartmentID,
            d.DepartmentName,
            e.PositionID,
            p.PositionName
        FROM Employees e
        LEFT JOIN Departments d 
            ON e.DepartmentID = d.DepartmentID
        LEFT JOIN Positions p 
            ON e.PositionID = p.PositionID
        WHERE e.EmployeeID = ?
    """, (employee_id,))

    row = cur.fetchone()

    if not row:
        return jsonify({
            "status": "error",
            "msg": "Employee not found"
        }), 404

    return jsonify({
        "EmployeeID": row[0],
        "FullName": row[1],
        "Email": row[2],
        "DateOfBirth": row[3],
        "Gender": row[4],
        "PhoneNumber": row[5],
        "HireDate": row[6],
        "Status": row[7],
        "DepartmentID": row[8],
        "DepartmentName": row[9],
        "PositionID": row[10],
        "PositionName": row[11]
    })

@router.route("/api/employees", methods=["POST"])
def add_employee():

    data = request.get_json()

    full_name = data.get("FullName")
    dob = data.get("DateOfBirth")
    gender = data.get("Gender")
    phone = data.get("PhoneNumber")
    email = data.get("Email")
    hire_date = data.get("HireDate")
    dept_id = data.get("DepartmentID") or None
    pos_id = data.get("PositionID") or None
    status = data.get("Status") or "Active"

    sql = get_sqlserver_connection()
    my = get_mysql_connection()

    try:
        cur = sql.cursor()

        # CHECK EMAIL
        cur.execute(
            "SELECT COUNT(*) FROM Employees WHERE Email = ?",
            (email,)
        )

        if cur.fetchone()[0] > 0:
            return jsonify({"status":"error","msg":"Email đã tồn tại"}), 400

        sql.autocommit = False
        my.start_transaction()

        # INSERT SQL SERVER
        cur.execute("""
            INSERT INTO Employees
            (FullName,DateOfBirth,Gender,PhoneNumber,Email,
            HireDate,Status,DepartmentID,PositionID)
            OUTPUT INSERTED.EmployeeID
            VALUES (?,?,?,?,?,?,?,?,?)
        """, (
            full_name,
            dob,
            gender,
            phone,
            email,
            hire_date,
            status,
            dept_id,
            pos_id
        ))

        new_id = cur.fetchone()[0]

        # INSERT MYSQL
        my_cur = my.cursor()

        my_cur.execute("""
            INSERT INTO employees_payroll
            (EmployeeID,FullName,Status,DepartmentID,PositionID)
            VALUES (%s,%s,%s,%s,%s)
        """, (
            new_id,
            full_name,
            status,
            dept_id,
            pos_id
        ))

        sql.commit()
        my.commit()

        return jsonify({
            "status":"success",
            "msg":f"Thêm nhân viên thành công (ID={new_id})"
        })

    except Exception as e:
        sql.rollback()
        my.rollback()
        return jsonify({"status":"error","msg":str(e)}), 500

@router.route("/api/employees/<int:employee_id>", methods=["PUT"])
def update_employee(employee_id):

    data = request.get_json()

    full_name = data.get("FullName")
    dob = data.get("DateOfBirth")
    gender = data.get("Gender")
    phone = data.get("PhoneNumber")
    email = data.get("Email")
    hire_date = data.get("HireDate")

    dept_id = data.get("DepartmentID") or None
    pos_id = data.get("PositionID") or None

    # 1 = Active, 0 = Inactive
    status = data.get("Status", "Active")

    sql = get_sqlserver_connection()
    my = get_mysql_connection()

    try:

        sql.autocommit = False
        my.start_transaction()

        cur = sql.cursor()

        # CHECK EMPLOYEE EXIST
        cur.execute(
            "SELECT COUNT(*) FROM Employees WHERE EmployeeID = ?",
            (employee_id,)
        )

        if cur.fetchone()[0] == 0:
            return jsonify({
                "status": "error",
                "msg": "Employee not found"
            }), 404

        # CHECK DUPLICATE EMAIL
        cur.execute("""
            SELECT COUNT(*)
            FROM Employees
            WHERE Email = ?
            AND EmployeeID <> ?
        """, (email, employee_id))

        if cur.fetchone()[0] > 0:
            return jsonify({
                "status": "error",
                "msg": "Email đã tồn tại"
            }), 400

        # UPDATE SQL SERVER
        cur.execute("""
            UPDATE Employees
            SET
                FullName = ?,
                DateOfBirth = ?,
                Gender = ?,
                PhoneNumber = ?,
                Email = ?,
                HireDate = ?,
                Status = ?,
                DepartmentID = ?,
                PositionID = ?
            WHERE EmployeeID = ?
        """, (
            full_name,
            dob,
            gender,
            phone,
            email,
            hire_date,
            status,
            dept_id,
            pos_id,
            employee_id
        ))

        # UPDATE MYSQL
        my_cur = my.cursor()

        my_cur.execute("""
            UPDATE employees_payroll
            SET
                FullName = %s,
                Status = %s,
                DepartmentID = %s,
                PositionID = %s
            WHERE EmployeeID = %s
        """, (
            full_name,
            status,
            dept_id,
            pos_id,
            employee_id
        ))

        sql.commit()
        my.commit()

        return jsonify({
            "status": "success",
            "msg": f"Cập nhật nhân viên thành công (ID={employee_id})"
        })

    except Exception as e:

        sql.rollback()
        my.rollback()

        return jsonify({
            "status": "error",
            "msg": str(e)
        }), 500

@router.route("/api/employees/<int:employee_id>", methods=["DELETE"])
def delete_employee(employee_id):

    sql = get_sqlserver_connection()
    my = get_mysql_connection()

    try:

        sql.autocommit = False
        my.start_transaction()

        cur = sql.cursor()

        # CHECK EMPLOYEE EXIST
        cur.execute(
            "SELECT COUNT(*) FROM Employees WHERE EmployeeID = ?",
            (employee_id,)
        )

        if cur.fetchone()[0] == 0:
            return jsonify({
                "status": "error",
                "msg": "Employee not found"
            }), 404

        # CHECK DIVIDENDS
        cur.execute("""
            SELECT COUNT(*)
            FROM Dividends
            WHERE EmployeeID = ?
        """, (employee_id,))

        if cur.fetchone()[0] > 0:

            sql.rollback()
            my.rollback()

            return jsonify({
                "status": "error",
                "msg": "Nhân viên có phiếu thưởng, không thể xóa"
            }), 400

        # DELETE MYSQL FIRST
        my_cur = my.cursor()

        my_cur.execute("""
            DELETE FROM attendance
            WHERE EmployeeID = %s
        """, (employee_id,))

        my_cur.execute("""
            DELETE FROM salaries
            WHERE EmployeeID = %s
        """, (employee_id,))

        my_cur.execute("""
            DELETE FROM employees_payroll
            WHERE EmployeeID = %s
        """, (employee_id,))

        # DELETE SQL SERVER
        cur.execute("""
            DELETE FROM Employees
            WHERE EmployeeID = ?
        """, (employee_id,))

        sql.commit()
        my.commit()

        return jsonify({
            "status": "success",
            "msg": f"Xóa nhân viên thành công (ID={employee_id})"
        })

    except Exception as e:

        sql.rollback()
        my.rollback()

        return jsonify({
            "status": "error",
            "msg": str(e)
        }), 500
    
    sql = get_sqlserver_connection()
    my = get_mysql_connection()

    sql.autocommit = False
    my.start_transaction()

    try:
        cur = sql.cursor()
        cur.execute("SELECT COUNT(*) FROM Dividends WHERE EmployeeID = ?", emp_id)
        
        if cur.fetchone()[0] > 0:
            return jsonify({"status":"error","msg":"Nhân viên có phiếu thưởng"}), 400
        cur.execute("DELETE FROM Employees WHERE EmployeeID = ?", emp_id)

        my_cur = my.cursor(dictionary=True)

        my_cur.execute("DELETE FROM employees_payroll WHERE EmployeeID = %s", (emp_id,))
        my_cur.execute("DELETE FROM attendance WHERE EmployeeID = %s", (emp_id,))
        my_cur.execute("DELETE FROM salaries WHERE EmployeeID = %s", (emp_id,))

        sql.commit()
        my.commit()

    except Exception as e:
        my.rollback()
        sql.rollback()
        return jsonify({"status":"error","msg":str(e)}), 500
    return jsonify({
        "status":"success",
        "msg":f"Xóa nhân viên thành công(ID={emp_id})"})