"""Ghi phiên bản Python, thư viện và cấu hình máy vào results/environment.txt (bước chung-truoc), hoặc vào
results/environment_<người>.txt khi một thành viên chạy phần của mình trên máy riêng
(`python -m src.run --who <người>` tự gọi bước này).

    python -m src.experiments.chung.env_info
    python -m src.experiments.chung.env_info --who khoa
"""
import argparse
import importlib
import os
import platform

from ...config import RESULTS_DIR, SEED

LIBS = [("numpy", "numpy"), ("pandas", "pandas"), ("scikit-learn", "sklearn"), ("scikit-image", "skimage"),
        ("opencv-python-headless", "cv2"), ("pillow", "PIL"),
        ("imagehash", "imagehash"), ("matplotlib", "matplotlib"), ("joblib", "joblib"),
        ("tensorflow", "tensorflow"), ("keras", "keras"), ("gradio", "gradio"),
        ("python-docx", "docx"), ("python-pptx", "pptx")]


def gpu_name() -> str:
    """Tên GPU mà TensorFlow dùng được, hoặc ghi rõ là chỉ dùng CPU."""
    try:
        import tensorflow as tf
        names = [tf.config.experimental.get_device_details(d).get("device_name", d.name)
                 for d in tf.config.list_physical_devices("GPU")]
    except Exception:
        names = []
    return ", ".join(names) or "none (chỉ dùng CPU)"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--who", choices=["quocduy", "thaiduy", "khoa"], help="ghi results/environment_<người>.txt")
    who = ap.parse_args().who
    os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")
    lines = [f"python {platform.python_version()}", f"platform {platform.platform()}",
             f"cpu_count {os.cpu_count()}", f"gpu {gpu_name()}", f"seed {SEED}", ""]
    for name, mod in LIBS:
        try:
            v = getattr(importlib.import_module(mod), "__version__", "?")
        except Exception as e:  # thư viện thiếu thì ghi rõ
            v = f"MISSING ({e.__class__.__name__})"
        lines.append(f"{name}=={v}")
    try:
        mem = [l for l in open("/proc/meminfo") if l.startswith("MemTotal")][0].split()[1]
        lines.insert(3, f"ram_gb {int(mem) / 1e6:.1f}")
    except Exception:
        pass
    (RESULTS_DIR / (f"environment_{who}.txt" if who else "environment.txt")).write_text(
        "\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
