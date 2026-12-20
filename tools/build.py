"""闖關問答建置：src/quiz.html 是唯一原始檔。
  python3 tools/build.py preplay   → pre-play/index.html（工作人員試玩版，網址在 /pre-play/ 會自動切成試玩模式）
  python3 tools/build.py official  → 根目錄 index.html（活動正式開放時才跑，會蓋掉「即將開放」頁）
"""
import pathlib, shutil, sys
root = pathlib.Path(__file__).resolve().parent.parent
src = root / "src" / "quiz.html"
target = {"preplay": root / "pre-play" / "index.html", "official": root / "index.html"}[sys.argv[1]]
target.parent.mkdir(exist_ok=True)
shutil.copyfile(src, target)
print("built", target.relative_to(root))
