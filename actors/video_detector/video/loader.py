from pathlib import Path
import requests

def download_video(url:str,output_path:Path)->Path:
    response=requests.get(url,stream=True)
    response.raise_for_status()

    with open(output_path,"wb") as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)

    return output_path