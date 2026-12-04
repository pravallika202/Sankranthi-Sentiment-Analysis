import os
import time
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load API key from .env file
load_dotenv()

model = "gemini-3.5-flash"
api_key = os.getenv("GOOGLE_API_KEY")
temperature = 0.1

# Check API key
if not api_key:
    raise ValueError("Google API key not found in .env file")

# Initialize LLM
llm = ChatGoogleGenerativeAI(
    model=model,
    google_api_key=api_key,
    temperature=temperature,
    max_retries=2
)

# Generate response
response = llm.invoke(
    """
    Analyze the cultural, business, and harvesting sentiment for the upcoming Sankranthi 2027 festival using LangChain and Google Gemini.



The analysis must cover all five South Indian states:

1. Andhra Pradesh
2. Telangana
3. Tamil Nadu
4. Kerala
5. Karnataka

Perform the following subtasks systematically.

### Subtask 1: Identify Business Regions

- Identify major business regions, cities, and districts in all five states.
- Identify regions with significant Sankranthi-related commercial, cultural, and agricultural activities.
- Consider festival shopping, retail markets, tourism, transportation, food businesses, and agricultural markets.
- Ensure that all five states are covered.

### Subtask 2: Identify Relevant Websites and Sources

- Identify reliable websites that provide relevant business, cultural, tourism, transportation, and agricultural information.
- Collect available information about festival shopping trends, retail sales, tourism activities, transportation demand, food businesses, and harvesting activities.
- Include website names and direct source URLs.
- Prefer official government websites, agricultural market portals, tourism departments, industry reports, and trusted news sources.
- Use recent and relevant information wherever available.
- Do not claim that a website or report confirms a fact unless the source actually supports that claim.

### Subtask 3: Consolidate and Analyze the Responses

Consolidate the collected information and analyze these three categories separately:

1. Cultural Sentiment:
   - Festival celebrations and traditions.
   - Public participation and cultural activities.
   - Regional differences in Sankranthi celebrations.
2. Business Sentiment:
   - Retail and festival shopping trends.
   - Tourism and transportation demand.
   - Food businesses and commercial activities.
   - Positive, negative, or neutral business outlook.
3. Harvesting Sentiment:
   - Crop harvesting activities.
   - Agricultural market trends.
   - Farmer expectations and agricultural conditions.
   - Regional differences in harvesting activities.

Additional requirements:

- Compare the trends across all five states.
- Clearly distinguish verified facts, estimates, and predictions.
- Provide a short explanation supporting each sentiment classification.
- Assign a data confidence level: High, Medium, or Low.
- Do not generate unsupported statistics, fake sources, or fabricated information.
- If reliable information is unavailable, mention "Data not available".

### Subtask 4: Generate Structured JSON Output

Convert all consolidated findings into valid, machine-readable JSON.



The JSON must include:

- Festival name and year.
- State name.
- Major business regions.
- Cities and districts.
- Relevant websites.
- Cultural sentiment.
- Business sentiment.
- Harvesting sentiment.
- Key findings.
- Verified facts, estimates, and predictions.
- Source URLs.
- Data confidence level.

Use only these sentiment labels:

- Positive
- Negative
- Neutral
- Mixed
- Insufficient Data

Ensure:

- All five states are included.
- The same JSON structure is followed for every state.
- All JSON keys and string values use double quotes.
- No comments or additional text are included inside the JSON.
- The final JSON is syntactically valid and machine-readable.

### Final Output

Provide:

1. A short summary of the overall Sankranthi 2027 sentiment.
2. A comparison of all five states.
3. The final structured JSON output.
4. A list of source websites used.

Use a clear step-by-step analysis process and provide concise reasoning summaries for the conclusions. Do not reveal private internal chain-of-thought. ee pormpt accuracy7 ivvu 10 ki
    
    """
)

print(response.content)

# Print output
# Print output
print("\nAnswer:")

if isinstance(response.content, list):
    for item in response.content:
        if item.get("type") == "text":
            print(item["text"])
else:
    print(response.content)

print("\nToken usage:", response.usage_metadata)