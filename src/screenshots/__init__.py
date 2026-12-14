import datetime
import pathlib
import arrow
import typer

app = typer.Typer()

@app.command()
def main(input_dir: str="/tmp/SCREENSHOT"):
    """Vita screenshots have a very "interesting" naming scheme

    ux0:/picture/SCREENSHOT/gf/Ciel nosurge_3.png

    Screenshots get hashed(?) somehow and put into a 2 letter folder based on
    whatever the hash result is (assuming it's even a hash).

    If there are multiple screenshots from the same game in the same "hash"
    folder, append numbers to the end to resolve collisions.
    """
    p = pathlib.Path(input_dir)
    screenshots = [f for f in p.glob("**/*.png")]

    pathlib.Path("out/").mkdir(exist_ok=True)

    for f in screenshots:
        # mtime on the input files is a naive datetime that's actually in utc
        mtime = datetime.datetime.fromtimestamp(f.stat().st_mtime)
        isotime = arrow.get(mtime).isoformat()

        # avoid collisions by including the dirname and filename to decollide,
        # vita's mtimes have minute resolution only and often collide
        #
        # this means it's not a strict ordering but it's close enough and most
        # importantly you don't lose files in the copying
        dirname = f.parts[-2]
        # final filename looks something like "2026-12-14T16:41:00+00:00-gf-Ciel nosurge_3.png"
        # gf is the folder it was in before, and Ciel nosurge_3.png was its original filename
        target = f"out/{isotime}-{dirname}-{f.stem}.png"

        f.copy(target, preserve_metadata=True)

if __name__ == '__main__':
    typer.run(main)
