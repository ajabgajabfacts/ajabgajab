"""shortcover.py — our own cover picture on every Short (2026-12-23, owner: "clickbait titles and photos are must").

Until now YouTube picked a frame from the middle of each Short, so our channel pages and search results showed half
sentences ("see the questioner, his"). The Data API takes covers for Shorts since 2026-11-03 (thumbnails.set, 9:16),
but only once the video has finished processing: set earlier, "the custom thumbnail might not be applied to the Short"
(developers.google.com/youtube/v3/docs/thumbnails/set). The swipe feed itself plays the video and shows no cover;
search, the channel page, the home page and suggested Shorts do.

Never raises: a Short without a cover is still a good Short. Cost: 50 quota units + 1 per look at the processing state.
"""
import time

WAIT_S, EVERY_S = 300, 15


def processed(yt, vid):
    r = yt.videos().list(part="processingDetails", id=vid).execute().get("items") or [{}]
    return (r[0].get("processingDetails") or {}).get("processingStatus")


def set_cover(yt, vid, image, wait=WAIT_S):
    """Wait for `vid` to finish processing (at most `wait` seconds), then give it `image`. True when it is set."""
    from googleapiclient.http import MediaFileUpload
    import safepic
    if not safepic.ok_file(image):
        return False
    try:
        end, st = time.time() + wait, None
        while True:
            st = processed(yt, vid)
            if st == "succeeded" or st in ("failed", "terminated") or time.time() > end:
                break
            time.sleep(EVERY_S)
        mime = "image/png" if str(image).lower().endswith(".png") else "image/jpeg"
        yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(image), mimetype=mime)).execute()
        print(f"[cover] set (processing: {st})")
        return st == "succeeded"
    except Exception as e:
        print(f"[cover] skipped: {str(e)[:160]}")
        return False
