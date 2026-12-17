#!/usr/bin/env python3
"""Ambil bank soal 'materi' dari ChemiGo (assets/bank-soal.js) ke data/soal.json.
Pakai: python3 tools/ambil_soal.py ../chemigo/assets/bank-soal.js"""
import json, sys
s = open(sys.argv[1], encoding='utf-8').read()
bank = json.loads(s[s.index('{'):s.rindex('}') + 1])['materi']
json.dump(bank, open('data/soal.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print({k: len(v) for k, v in bank.items()})
