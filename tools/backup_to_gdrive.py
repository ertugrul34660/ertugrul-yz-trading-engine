import os
import subprocess
import zipfile

PARENT_ID = "1C_-DTzNWPb5qdm_E6LqYjcFq7ishbXr1"
PROJ_DIR = r"C:\Users\ertug\.gemini\antigravity\scratch\04-Finans-Borsa-ve-Ticaret\ertugrul-yz-alsat-botu"
ARTIFACT_DIR = r"C:\Users\ertug\.gemini\antigravity\brain\9281493a-d491-4b15-95c6-5b06be34ccad"
ZIP_PATH = os.path.join(PROJ_DIR, "Ertugrul_YZ_Alsat_Botu_Tam_Kod_Yedegi_26Kasim2026.zip")

print("1. Creating zip archive of the bot codebase...")
with zipfile.ZipFile(ZIP_PATH, 'w', zipfile.ZIP_DEFLATED) as zipf:
    for root, dirs, files in os.walk(PROJ_DIR):
        # Exclude existing zip, venv, pycache
        if ".git" in root or "__pycache__" in root or "venv" in root:
            continue
        for file in files:
            if file.endswith(".zip") or file.endswith(".log"):
                continue
            full_path = os.path.join(root, file)
            arcname = os.path.relpath(full_path, PROJ_DIR)
            zipf.write(full_path, arcname)

print(f"Archive created: {ZIP_PATH} ({os.path.getsize(ZIP_PATH) / 1024:.1f} KB)")

files_to_upload = [
    ZIP_PATH,
    os.path.join(ARTIFACT_DIR, "Ertugrul_YZ_Borsa_Stratejik_Sunumu.pptx"),
    os.path.join(ARTIFACT_DIR, "sunum.html"),
    os.path.join(ARTIFACT_DIR, "ertugrul_yz_holding_stratejik_sunum.md"),
    os.path.join(ARTIFACT_DIR, "chart_portfolio_growth.png"),
    os.path.join(ARTIFACT_DIR, "chart_asset_allocation.png"),
    os.path.join(ARTIFACT_DIR, "chart_warrants_targets.png"),
    os.path.join(PROJ_DIR, "autonomous_brain", "core", "orb_institutional_engine.py"),
    os.path.join(PROJ_DIR, "autonomous_brain", "core", "seans_rutin_yoneticisi.py"),
    os.path.join(PROJ_DIR, "autonomous_brain", "core", "five_min_quantum_scout_and_trader.py"),
    os.path.join(PROJ_DIR, "data", "bist_permanent_memory_ledger.json")
]

print("\n2. Uploading files to Google Drive folder Ertugrul_YZ_Finans_Cloud...")
uploaded_files = []
for filepath in files_to_upload:
    if not os.path.exists(filepath):
        print(f"[-] File not found: {filepath}")
        continue
    filename = os.path.basename(filepath)
    print(f"[+] Uploading {filename}...")
    cmd = ["gdrive", "mutate", "upload", filepath, "--parent", PARENT_ID]
    res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    if res.returncode == 0:
        print(f"    -> OK: {res.stdout.strip()}")
        uploaded_files.append(filename)
    else:
        print(f"    -> ERR: {res.stderr.strip() or res.stdout.strip()}")

print(f"\n3. Total {len(uploaded_files)} files successfully uploaded to Google Drive!")
