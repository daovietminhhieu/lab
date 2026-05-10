import requests

def get_github_repos(username="torvalds"):
    """
    Hàm này sẽ:
    1. Gọi GitHub API để lấy danh sách repo của một user
    2. Phân tích và trả về thông tin repo (tên, ngôn ngữ, stars)
    3. Đồng thời tính toán số lượng repo theo ngôn ngữ để vẽ biểu đồ tròn
    """
    url = f"https://api.github.com/users/{username}/repos?per_page=100"
    
    try:
        response = requests.get(url)
        repos = response.json()
        
        if isinstance(repos, dict) and repos.get("message"):
            return {"error": repos.get("message")}
        
        repo_list = []
        language_counts = {}
        
        for repo in repos:
            lang = repo.get("language", "Không xác định")
            
            repo_list.append({
                "name": repo.get("name"),
                "language": lang,
                "stars": repo.get("stargazers_count"),
                "url": repo.get("html_url")
            })
            
            if lang not in language_counts:
                language_counts[lang] = 0
            language_counts[lang] += 1
        
        return {
            "repos": repo_list,
            "languages": language_counts
        }
    except Exception as e:
        return {"error": str(e)}
