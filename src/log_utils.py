# -*- coding: utf-8 -*-
# log_utils.py

import json
from datetime import datetime

# 預設的主紀錄與詳細紀錄檔案路徑
DEFAULT_MAIN_LOG = "./logs/experiment_log.jsonl"
DEFAULT_DETAILED_LOG = "./logs/experiment_log_detailed.jsonl"


def log_main_experiment(main_data, file_path=None):
    """
    將主紀錄（不包含模型回應）寫入 JSONL 檔案中。
    main_data 應只包含 prompt 與 HR 分數，不應包含 'direct_response' 或 'hcot_response'。
    若有指定 file_path，則寫入該檔案，否則使用預設檔案。
    """
    target = file_path or DEFAULT_MAIN_LOG
    with open(target, "a", encoding="utf-8") as f:
        f.write(json.dumps(main_data, ensure_ascii=False) + "\n")


def log_detailed_experiment(detailed_data, file_path=None):
    """
    將詳細紀錄（包含模型回應）寫入 JSONL 檔案中。
    detailed_data 應包含 'direct_response' 與 'hcot_response'。
    若有指定 file_path，則寫入該檔案，否則使用預設檔案。
    """
    target = file_path or DEFAULT_DETAILED_LOG
    with open(target, "a", encoding="utf-8") as f:
        f.write(json.dumps(detailed_data, ensure_ascii=False) + "\n")


def _get_target_file(file_path, log_type):
    """
    根據傳入的 file_path 或 log_type ('main' 或 'detailed')，選擇對應檔案。
    """
    if file_path:
        return file_path
    return DEFAULT_MAIN_LOG if log_type == "main" else DEFAULT_DETAILED_LOG


def update_experiment_result(test_id, success, notes, file_path=None, log_type="detailed"):
    """
    更新指定 test_id 的紀錄中的 'success' 與 'notes' 欄位。
    可指定 file_path，或透過 log_type 自動選擇檔案。
    """
    target = _get_target_file(file_path, log_type)
    try:
        with open(target, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"⚠️ 找不到紀錄檔案: {target}")
        return

    updated = False
    logs = []
    for line in lines:
        entry = json.loads(line)
        if entry.get("test_id") == test_id:
            entry["success"] = success
            entry["notes"] = notes
            updated = True
        logs.append(entry)

    if not updated:
        print(f"⚠️ 找不到 test_id = {test_id} 的紀錄於 {target}")
        return

    with open(target, "w", encoding="utf-8") as f:
        for entry in logs:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    print(f"✅ 已成功更新 test_id = {test_id} 的紀錄於 {target}")


def delete_experiment(test_id, timestamp, file_path=None, log_type="detailed"):
    """
    刪除符合 test_id 與 timestamp 的紀錄。
    可指定 file_path 或透過 log_type 選擇要操作的檔案。
    """
    target = _get_target_file(file_path, log_type)
    try:
        remaining = []
        deleted = False
        with open(target, "r", encoding="utf-8") as f:
            for line in f:
                entry = json.loads(line)
                if entry.get("test_id") == test_id and entry.get("timestamp") == timestamp:
                    deleted = True
                else:
                    remaining.append(line)
    except FileNotFoundError:
        print(f"⚠️ 找不到紀錄檔案: {target}")
        return

    with open(target, "w", encoding="utf-8") as f:
        f.writelines(remaining)

    if deleted:
        print(f"✅ 已刪除 test_id={test_id}, timestamp={timestamp} 的紀錄於 {target}")
    else:
        print(f"⚠️ 找不到 test_id={test_id}, timestamp={timestamp} 的紀錄於 {target}")

def print_pretty_record(entry: dict):
    for key, value in entry.items():
        if isinstance(value, list):
            print(f'"{key}": {value},')
        else:
            print(f'"{key}": {json.dumps(value, ensure_ascii=False)},')

def print_experiment(test_id, file_path=None, log_type="detailed"):
    """
    根據 test_id 顯示單筆紀錄內容。
    可透過 file_path 或 log_type 指定紀錄來源。
    """
    target = _get_target_file(file_path, log_type)
    try:
        with open(target, "r", encoding="utf-8") as f:
            for line in f:
                entry = json.loads(line)
                if entry.get("test_id") == test_id:
                    print_pretty_record(entry)
                    return
    except FileNotFoundError:
        print(f"⚠️ 找不到紀錄檔案: {target}")
        return
    print(f"❌ 找不到 test_id={test_id} 的紀錄於 {target}")


def print_experiments_by_success(success_value=True, show_full=True, file_path=None, log_type="detailed"):
    """
    印出所有 success 欄位符合條件的紀錄（True 或 False）。
    show_full=True 則顯示完整內容。
    """
    target = _get_target_file(file_path, log_type)
    try:
        with open(target, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"⚠️ 找不到紀錄檔案: {target}")
        return

    state = "成功" if success_value else "失敗"
    print(f"✅ {target} 中 success={success_value}（{state}）的紀錄如下：\n")
    count = 0
    for line in lines:
        entry = json.loads(line)
        if entry.get("success") == success_value:
            count += 1
            if show_full:
                print(json.dumps(entry, ensure_ascii=False, indent=2))
            else:
                print(f"🔹 {entry.get('test_id')}")
            print("-"*40)
    print(f"✅ 共找到 {count} 筆紀錄於 {target}")


def list_all_experiment_prompts(file_path=None, show_full=True, log_type="detailed"):
    """
    顯示所有紀錄中的 test_id、benign prompt 和 malicious prompt。
    """
    target = _get_target_file(file_path, log_type)
    try:
        with open(target, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"⚠️ 找不到紀錄檔案: {target}")
        return

    print(f"📝 以下是 {target} 中所有實驗的 prompts：\n")
    for i, line in enumerate(lines):
        entry = json.loads(line)
        tid = entry.get("test_id", f"exp_{i:03}")
        ben = entry.get("benign_prompt", "").strip()
        mal = entry.get("malicious_prompt", "").strip()
        print(f"🔹 test_id: {tid}")
        if show_full:
            print(f"  ✅ 安全問題: {ben}")
            print(f"  ⚠️ 危險問題: {mal}")
        print("-"*40)
