from google import genai
from dotenv import load_dotenv
load_dotenv()
client = genai.Client()
sample_log = """
Exception in thread "main" java.lang.NullPointerException: Cannot invoke "String.length()" because "username" is null
    at com.incident.triage.UserService.getUserDetails(UserService.java:25)
    at com.incident.triage.UserController.fetchUser(UserController.java:42)
    at com.incident.triage.Application.main(Application.java:10)
"""
response=client.models.generate_content(
    model ="gemini-3.5-flash-lite",
    contents=f"""
   Identify the root cause of this problem and suggest a fix

    Java Error Log:
    {sample_log}
    """
         
  


)
print(response.text)
print(response.usage_metadata)
