from runner import fetch_smart_data, get_drive_list
from aihandler import make_query

def main():
    drives = get_drive_list()
    disk_output = ""
    for drive in drives:
        try:
            smart_data = fetch_smart_data(drive)
            disk_output += f"==== {drive} ====\n{smart_data}\n"
        except Exception as e:
            disk_output += f"==== {drive} ====\nCOLLECTION FAILED: {str(e)}\n"

    query = make_query(disk_output)
    print(query)

if __name__ == "__main__":
    main()