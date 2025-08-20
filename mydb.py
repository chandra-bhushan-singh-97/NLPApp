import json

class Database:
    
    def add_data(self,name,email,password):

        with open('db.json', 'r') as rf:
            database = json.load(rf)

        if email in database:
            return 0
        else:
            database[email] = [name,password]
            with open('db.json', 'w') as wf:
                json.dump(database, wf)
            return 1
        
    def search(self,email,password):
        
        with open('db.json','r') as rf:
            database = json.load(rf)
            if email in database:
                if database[email][1] == password:
                    return 1
                else:
                    return 0
                
            else:
                return 0
            
    def clean_blank_entries(self):
        """Remove entries with blank name, email, or password"""
        try:
            with open('db.json', 'r') as rf:
                database = json.load(rf)
        except (json.JSONDecodeError, FileNotFoundError):
            print("No database file found")
            return

        # Create new database without blank entries
        cleaned_database = {}
        removed_count = 0
        
        for email, data in database.items():
            # Check if email is blank or data contains blank values
            if email.strip() and data[0].strip() and data[1].strip():
                cleaned_database[email] = data
            else:
                removed_count += 1
                print(f"Removing blank entry: email='{email}', data={data}")
        
        # Save the cleaned database
        with open('db.json', 'w') as wf:
            json.dump(cleaned_database, wf, indent=2)
        
        print(f"Cleaned database: removed {removed_count} blank entries")
        return removed_count
