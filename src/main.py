import os
import shutil


def delete_destination(path):
    try:
        shutil.rmtree(path)
        print(f"Everything in {path} deleted")
    except Exception:
        print(f'"{path}" does not exists!')


def copy_content(src, dst):
    os.mkdir(dst)
    src_items = os.listdir(src)

    for item in src_items:
        item_src = f"{src}/{item}"
        item_dst = f"{dst}/{item}"
        print(f'Copy "{item_src}" -> "{item_dst}"')

        if os.path.isfile(item_src):
            shutil.copy(item_src, item_dst)
        else:
            copy_content(item_src, item_dst)


def main():
    src = "static"
    dst = "public"
    delete_destination(dst)
    copy_content(src, dst)


main()
