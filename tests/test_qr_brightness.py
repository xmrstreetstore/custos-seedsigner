from unittest.mock import patch

from seedsigner.helpers.qr import QR


def _corner(img):
    # The QR's quiet zone (border) shows the background colour
    return img.getpixel((1, 1))[:3]


def test_brightness_without_qrencode():
    """The OS image has no qrencode binary: the fallback encoder must still use the
    requested background colour, or UP/DOWN on the QR screen change nothing."""
    with patch.object(QR, "_has_qrencode", False):
        qr = QR()
        dark = qr.qrimage_io("UR:CRYPTO-ACCOUNT/TEST", 240, 240, border=2, background_color="1f1f1f")
        bright = qr.qrimage_io("UR:CRYPTO-ACCOUNT/TEST", 240, 240, border=2, background_color="ffffff")
        hashed = qr.qrimage_io("UR:CRYPTO-ACCOUNT/TEST", 240, 240, border=2, background_color="#7c7c7c")
    assert _corner(dark) == (0x1f, 0x1f, 0x1f)
    assert _corner(bright) == (0xff, 0xff, 0xff)
    assert _corner(hashed) == (0x7c, 0x7c, 0x7c)


def test_qrencode_not_spawned_when_missing():
    with patch.object(QR, "_has_qrencode", False), patch("subprocess.call") as call:
        QR().qrimage_io("hello", 240, 240, border=2, background_color="bdbdbd")
    call.assert_not_called()
