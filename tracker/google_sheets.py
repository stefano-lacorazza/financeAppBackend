from google.oauth2 import service_account
from googleapiclient.discovery import build

class GoogleSheetsHelper:
    def __init__(self, credentials_json, spreadsheet_id):
        self.spreadsheet_id = spreadsheet_id
        self.creds = service_account.Credentials.from_service_account_file(
            credentials_json,
            scopes=["https://www.googleapis.com/auth/spreadsheets"]
        )
        self.service = build('sheets', 'v4', credentials=self.creds)

    def read_sheet(self, range_name):
        sheet = self.service.spreadsheets()
        result = sheet.values().get(spreadsheetId=self.spreadsheet_id, range=range_name).execute()
        return result.get('values', [])

    def write_sheet(self, range_name, values):
        sheet = self.service.spreadsheets()
        body = {'values': values}
        result = sheet.values().update(
            spreadsheetId=self.spreadsheet_id,
            range=range_name,
            valueInputOption='RAW',
            body=body
        ).execute()
        return result
