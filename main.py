from google import genai
from dotenv import load_dotenv
import json
load_dotenv()
client = genai.Client()
required_fields = {
    "root_cause",
    "severity",
    "evidence",
    "suggested_fix"
}
def analyze_log(log_text):
    try:
        response=client.models.generate_content(
            model ="gemini-3.5-flash-lite",
            contents=f"""
           Analyze the following Java error log and identify the root cause.

Return the response in valid JSON only, using exactly these four fields:

{{
    "root_cause": "A concise explanation of the root cause",
    "severity": "LOW, MEDIUM, HIGH, or CRITICAL",
    "evidence": "Relevant file name and line number from the log",
    "suggested_fix": "A practical solution to fix the issue"
}}

Rules:
1. Do not include Markdown code fences.
2. Do not add explanations outside the JSON object.
3. Do not invent evidence that is not present in the log.
4. If the available information is insufficient, clearly mention that in the relevant field.

Java Error Log:
{log_text}
            """)
        result= json.loads(response.text)
        if(required_fields.issubset(result.keys())):
            return result
        else:
            print("Diiferent response")
            return None
        

    except Exception as e:
        print(f"Error occurred: {e}")
        return None

    

result=analyze_log("""
Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: Index 5 out of bounds for length 3
    at com.incident.triage.OrderService.calculateTotal(OrderService.java:42)
    at com.incident.triage.OrderController.processOrder(OrderController.java:28)
    at com.incident.triage.Application.main(Application.java:15)
""")
if(result is None):
    print("Error Occured")
else:
    print(result)


