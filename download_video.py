import requests
import os

# 保存先フォルダの作成
os.makedirs('data', exist_ok=True)

# サンプル動画のURL
url = "https://v.pexels.com/video-files/2544256/2544256-uhd_2560_1440_30fps.mp4"
output_path = "data/sample_sports.mp4"

print("Downloading sample video using 'requests'...")

try:
    # ユーザーエージェントを設定（ブラウザからのアクセスに見せかける）
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    response = requests.get(url, headers=headers, stream=True, timeout=30)
    response.raise_for_status() # エラーがあれば例外を投げる

    with open(output_path, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)
            
    print(f"Video saved to {output_path}")

except Exception as e:
    print(f"Failed to download: {e}")