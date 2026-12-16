"""Create a start/peak/end contact sheet from a constant-frame-rate edit."""
import argparse
import cv2
import numpy as np

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video")
    parser.add_argument("out")
    parser.add_argument("scenes", nargs="+", help="start:peak:end in seconds, end exclusive")
    args = parser.parse_args()
    cap = cv2.VideoCapture(args.video)
    fps, count = cap.get(5), int(cap.get(7))
    if not cap.isOpened() or fps <= 0 or count < 1:
        parser.error("Cannot read video")
    rows = []
    for num, scene in enumerate(args.scenes, 1):
        start, peak, end = map(float, scene.split(":"))
        if not 0 <= start <= peak < end <= count / fps + 0.0001:
            parser.error(f"Invalid interval {scene}, duration {count/fps:.3f}")
        row = []
        for frame in (int(start*fps), int(peak*fps), min(count-1,int(np.ceil(end*fps))-1)):
            cap.set(cv2.CAP_PROP_POS_FRAMES, frame)
            ok, img = cap.read()
            if not ok:
                parser.error(f"Missing frame {frame}")
            scale = 320/max(img.shape[:2])
            img = cv2.resize(img, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
            img = cv2.copyMakeBorder(img,24,2,2,2,cv2.BORDER_CONSTANT)
            cv2.putText(img, f"{num:02} / f{frame} / {frame/fps:.2f}s", (5,16),0,.43,(240,240,240),1,cv2.LINE_AA)
            row.append(img)
        rows.append(np.hstack(row))
    cap.release()
    if not cv2.imwrite(args.out, np.vstack(rows)):
        raise OSError(args.out)

if __name__ == "__main__":
    main()
