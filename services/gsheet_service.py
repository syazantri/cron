import gspread
from oauth2client.service_account import ServiceAccountCredentials
import os, json
from google.oauth2 import service_account

SHEETS_CONFIG = {
    "CONCO_DELCO": {
        "spreadsheet_id": "1QZkbQXbC9S8cEKFSR9tm2C8E1K4NLDeUvCjwtFBbdQU",
        "range": "1. Conco Delco DE!A2:K",
    },
    "CREDIT_APPROVAL": {
        "spreadsheet_id": '1QZkbQXbC9S8cEKFSR9tm2C8E1K4NLDeUvCjwtFBbdQU',
        "range": '3. Credit Approval!A2:P',
    },
    "KONTRAK_AM": {
        "spreadsheet_id": '1QZkbQXbC9S8cEKFSR9tm2C8E1K4NLDeUvCjwtFBbdQU',
        "range": '4. Kontrak AM!A2:O',
    },
    "KONTRAK_DE": {
        "spreadsheet_id": '1QZkbQXbC9S8cEKFSR9tm2C8E1K4NLDeUvCjwtFBbdQU',
        "range": '2. Kontrak DE!A2:O',
    },
    "MAPPING_PIC": {
        "spreadsheet_id": '1QZkbQXbC9S8cEKFSR9tm2C8E1K4NLDeUvCjwtFBbdQU',
        "range": '5. Mapping PIC!A2:F',
    },
}


def transform_conco_delco(values):
    result = []
    for idx, row in enumerate(values):
        if len(row) < 10:
            continue
        result.append({
            "id": idx + 1,
            "supplier": row[0],
            "tahun": row[1],
            "triwulan": row[2],
            "endCustomer": row[3],
            "jenisItem": row[4],
            "status": row[5],
            "tanggalMulai": row[6],
            "tanggalBerakhir": row[7],
            "pejabatOtorisasi": row[8],
            "notes": row[9],
        })
    return result


def transform_kontrak_am(values):
    result = []
    for idx, row in enumerate(values):
        if len(row) < 15:
            continue
        result.append({
            "id": idx + 1,
            "tahun": row[0],
            "triwulan": row[1],
            "nomorKontrak": row[2],
            "marketer": row[3],
            "endCustomer": row[4],
            "jenisItem": row[5],
            "status": row[6],
            "tanggalMulai": row[7],
            "tanggalBerakhir": row[8],
            "metodePembayaran": row[9],
            "jenisKredit": row[10],
            "estimatedRevenue": row[11],
            "estimatedProfit": row[12],
            "estimatedPocketMargin": row[13],
            "pejabatOtorisasi": row[14],
        })
    return result


def transform_kontrak_de(values):
    result = []
    for idx, row in enumerate(values):
        if len(row) < 15:
            continue
        result.append({
            "id": idx + 1,
            "tahun": row[0],
            "triwulan": row[1],
            "nomorKontrak": row[2],
            "marketer": row[3],
            "endCustomer": row[4],
            "jenisItem": row[5],
            "status": row[6],
            "tanggalMulai": row[7],
            "tanggalBerakhir": row[8],
            "metodePembayaran": row[9],
            "jenisKredit": row[10],
            "estimatedRevenue": row[11],
            "estimatedProfit": row[12],
            "estimatedPocketMargin": row[13],
            "pejabatOtorisasi": row[14],
        })
    return result


def transform_credit_approval(values):
    result = []
    for idx, row in enumerate(values):
        if len(row) < 16:
            continue
        result.append({
            "id": idx + 1,
            "tahun": row[0],
            "triwulan": row[1],
            "jumlahSP": row[2],
            "marketer": row[3],
            "endCustomer": row[4],
            "jenisCA": row[5],
            "perkiraanVolume": row[6],
            "nilaiTransaksiPerBulan": row[7],
            "otorisasiPengusul": row[8],
            "otorisasiFinance": row[9],
            "status": row[10],
            "nomorCA": row[11],
            "tanggalMulai": row[12],
            "tanggalBerakhir": row[13],
            "creditLimit": row[14],
            "top": row[15],
        })
    return result


def transform_mapping_
