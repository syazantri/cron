from services.gsheet_service import get_sheet_data

def transform_contract_data(sheet_key: str, values: list[list[str]]) -> list[dict]:
    if sheet_key == "KONTRAK_DE":
        return [
            {
                "id": i + 1,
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
            }
            for i, row in enumerate(values)
            if len(row) >= 15
        ]
    return []
