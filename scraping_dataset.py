import pandas as pd
from youtube_comment_downloader import YoutubeCommentDownloader, SORT_BY_POPULAR

downloader = YoutubeCommentDownloader()

video_ids = [
    'a2WXt0aW76g',
    'xefYpQRqxUU',
    'D_atWzv8Zy4',
    'f5scSE6Sa9Q',
    'JpRdfKH4PHA',
    'DG3ld2bPrkA',
    '0BRFlBVWH3c',
    'T7xGBztIu6k',
    'o1xsOdtuLRE',
    'wmlyu1S0I2o',
    'bvgRUqjQXC8',
    'wvU2xoZeAUg',
    'WjNRWr4lJqk',
    'eZzMMbZ3qD8',
    'BSZ0M9uFBDs',
    'T-PbcRSJN0Q'
]

all_comments = []
MAX_COMMENTS = 50000

for video_id in video_ids:
    url = f"https://www.youtube.com/watch?v={video_id}"
    print(f"\nScraping: {url}")

    try:
        comments = downloader.get_comments_from_url(url, sort_by=SORT_BY_POPULAR)
        count = 0

        for comment in comments:
            text = comment['text'].strip()
            if text and len(text) > 3:
                all_comments.append({
                    'Review'  : text,
                    'video_id': video_id,
                    'likes'   : comment.get('like_count', 0),
                    'author'  : comment.get('author', 'Unknown')
                })
                count += 1
            if count >= 10000:
                break

        print(f"  {count} komentar berhasil | Total: {len(all_comments)}")

    except Exception as e:
        print(f"  Error: {e}")
        continue

    if len(all_comments) >= MAX_COMMENTS:
        print(f"Target {MAX_COMMENTS} komentar tercapai!")
        break

df = pd.DataFrame(all_comments)
df.to_csv('dataset.csv', index=False, encoding='utf-8')

print(f"\nTotal {len(df)} komentar disimpan ke dataset.csv")
print(f"Shape: {df.shape}")
print(df['video_id'].value_counts())
