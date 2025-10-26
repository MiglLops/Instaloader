import instaloader
L = instaloader.Instaloader(
    download_comments=False,
    save_metadata=False,
    compress_json=False,
    post_metadata_txt_pattern="",
    download_video_thumbnails=False
)
def baixar():
    url = input("URL >> ")

    shortcode = url.split("/")[-2]

    post = instaloader.Post.from_shortcode(L.context, shortcode)
    print("...")
    L.download_post(post, target="Downloads instaloader")
    print("Download concluido.")
    novamente = input("Deseja baixar novamente? s/n ")
    if novamente == "n":
        exit
    else:
        baixar()
baixar()