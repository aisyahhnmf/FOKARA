
import cv2

from app.services.cv.head_motion import predict_head_motion


def test_predict_head_motion_available():
    """Memastikan fungsi prediksi head motion tersedia."""
    assert callable(predict_head_motion)


def main():
    """Pengujian head motion secara langsung menggunakan webcam."""
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("[ERROR] Webcam tidak dapat dibuka.")
        return

    print("[INFO] Head motion testing dimulai.")
    print("[INFO] Tekan Q untuk keluar.")

    try:
        while True:
            success, frame = camera.read()

            if not success:
                print("[ERROR] Gagal membaca frame.")
                break

            result = predict_head_motion(frame)

            label = result["predicted_label"]
            confidence = result["confidence"] * 100

            text = f"{label} ({confidence:.2f}%)"

            cv2.putText(
                frame,
                text,
                (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2,
                cv2.LINE_AA
            )

            cv2.imshow("FOKARA - Head Motion Testing", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()