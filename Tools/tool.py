from pypdf import PdfReader

tools = [
    {
        "type" : "function",
        "function":{
            "name": "check_calendar",
            "description": "Check Calendar events",
            "parameters": {
                "type": "object",
                "properties": {
                    "date": {"type" : "string"}
                },
                "required": ["date"]

            }
        }
    },
    {
        "type" : "function",
        "function":{
            "name": "check_email",
            "description": "Check Emails",
            "parameters": {
                "type": "object",
                "properties": {
                    "date": {"type" : "string"}
                },
                "required": ["date"]

            }
        }
    },
    {
         "type": "function",
         "function":{
              "name": "summarize_document",
              "description": "Summarize document and return as a string",
              "parameters": {
                   "type" : "object",
                   "properties":{
                        "file" : {"type": "string"}
                   },
                   "required" : ["file"]
              }
         }
    }
]

def check_calendar(date):
    return "11:30 standup, 5:30 TAG Walthrough"

def check_email(date):
       return (
        f"📧 Emails for {date}:\n"
        "- 3 unread messages\n"
        "- Latest: 'Meeting reminder' from boss@company.com\n"
        "- Also: 'Lunch invite' from alice@example.com"
    )
def summarize_document(file):
    text = ""
    reader =  PdfReader(file)
    for page in reader.pages:
        text += page.extract_text()
    return text
         


def exceute_tool(name, args):
    if name == "check_calendar":
        return check_calendar(**args)
    if name == "check_email":
        return check_email(**args)
    if name == "summarize_document":
        return summarize_document(**args)
    return f"Unknow tool: {name}"