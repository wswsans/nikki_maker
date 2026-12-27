import sys
import json
import tweepy
import argparse

def load_config(config_path):
    if config_path == None:
        config_path = "config.json"
    with open(config_path, "r") as f:
        return json.load(f)

def tweet_text_and_image(text, image_path=None, config_path=None):
    config = load_config(config_path)

    client = tweepy.Client(
        consumer_key=config["consumer_key"],
        consumer_secret=config["consumer_secret"],
        access_token=config["access_token"],
        access_token_secret=config["access_token_secret"]
    )

    media_ids = None
    if image_path:
        # v1.1 APIで画像アップロード
        auth = tweepy.OAuth1UserHandler(
            config["consumer_key"],
            config["consumer_secret"],
            config["access_token"],
            config["access_token_secret"]
        )
        api = tweepy.API(auth)
        media = api.media_upload(filename=image_path)
        media_ids = [media.media_id]

    # ツイート
    # client.create_tweet(text=text, media_ids=media_ids)
    response = client.create_tweet(text=text, media_ids=media_ids)

    tweet_id = response.data["id"]
    user_id = response.data.get("author_id")  # 念のため取得
    url = f"https://twitter.com/{config['twitter_name']}/status/{tweet_id}?mx=1"
    print("Tweet URL:", url)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("text", help="ツイートするテキスト")
    parser.add_argument("-i", "--image", help="画像ファイルパス", default=None)
    parser.add_argument("-c", "--config", help="コンフィグファイル", default=None)
    args = parser.parse_args()

    tweet_text_and_image(args.text, args.image, args.config)
