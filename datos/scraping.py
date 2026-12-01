from youtube_comment_downloader import YoutubeCommentDownloader
from itertools import islice
import pandas as pd
videos = {"V02":"wFRU0lc_17A", "V03":"SMmoxhKfW-o", "V04":"AVSpCrpJqzI", "V05":"CDb7NdWBQ8o"}
datos = []
for codigo, video in videos.items():
    url = f"https://www.youtube.com/watch?v={video}"
    try:
        for c in islice(YoutubeCommentDownloader().get_comments_from_url(url), 50):
            datos.append(dict(Video=codigo, URL=url, Comentario=c.get("text", ""), Likes=c.get("votes", ""), Fecha=c.get("time", "")))
    except Exception as e:
        print(codigo, e)
pd.DataFrame(datos).to_csv("Scraping_Comentarios.csv", index=False, encoding="utf-8-sig")
