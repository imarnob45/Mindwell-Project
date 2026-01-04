import datetime
from db_connect import execute_query

def cleanup_old_data(years_to_keep=1):
    """
    Cleans up old data from various tables in the Mindwell database.
    Data older than `years_to_keep` will be deleted.
    """
    print(f"Starting data cleanup: Deleting data older than {years_to_keep} year(s).")
    
    threshold_date = datetime.datetime.now() - datetime.timedelta(days=365 * years_to_keep)
    print(f"Cleanup threshold date: {threshold_date.strftime('%Y-%m-%d %H:%M:%S')}")

    tables_to_cleanup = {
        # Table: (Timestamp Column)
        "ai_chat_logs": "Timestamp",
        "mood_logs": "Log_Timestamp",
        "panic_logs": "Log_Timestamp",
        "notifications": "Time",
        "reviews": "Created_At",
        # For appointments, we might want to keep them longer or archive, 
        # but for cleanup, let's target related logs.
        # "appointments": "Status", # Would need more complex logic based on 'Completed' status and Date from slots
        "journals": "Log_Timestamp",
        "test_results": "Result_Date", # Note: Result_Date is DATE, comparison will be on date part only
        "forum_posts": "Created_At",
        "forum_replies": "Created_At",
    }

    for table, timestamp_column in tables_to_cleanup.items():
        try:
            if table == "test_results":
                # Special handling for DATE column type
                delete_query = f"DELETE FROM {table} WHERE {timestamp_column} < %s"
                rows_deleted = execute_query(delete_query, (threshold_date.date(),))
            else:
                delete_query = f"DELETE FROM {table} WHERE {timestamp_column} < %s"
                rows_deleted = execute_query(delete_query, (threshold_date,))
            print(f"  - Deleted {rows_deleted} rows from {table}.")
        except Exception as e:
            print(f"  - Error cleaning up {table}: {e}")
            
    print("Data cleanup complete.")

if __name__ == "__main__":
    cleanup_old_data(years_to_keep=2) # Example: keep data for 2 years
