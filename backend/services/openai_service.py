import openai
import os
import json
from typing import Dict, List, Any
from dotenv import load_dotenv

load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")

class OpenAIService:
    def __init__(self):
        self.client = openai.OpenAI()

    def analyze_sales_trends(self, sales_data: List[Dict]) -> Dict[str, Any]:
        """Analyze sales trends and provide insights"""
        prompt = f"""
        Analyze the following sales data and provide insights:
        {json.dumps(sales_data, indent=2)}

        Please provide:
        1. Sales trend analysis
        2. Seasonal patterns
        3. Top performing products
        4. Recommendations for inventory management
        5. Demand forecasting for next 30 days

        Format the response as JSON with clear sections.
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
                max_tokens=1000
            )
            content = response.choices[0].message.content
            return json.loads(content)
        except Exception as e:
            return {"error": str(e), "analysis": "Unable to analyze sales trends"}

    def explain_inventory_decision(self, item_data: Dict, decision: Dict) -> str:
        """Generate AI explanation for inventory decisions"""
        prompt = f"""
        Explain the following inventory management decision:

        Item: {json.dumps(item_data, indent=2)}
        Decision: {json.dumps(decision, indent=2)}

        Provide a clear, business-friendly explanation of why this decision was made, including the reasoning process and expected outcomes.
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
                max_tokens=500
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Unable to generate explanation: {str(e)}"

    def explain_workforce_decision(self, staffing_data: Dict, decision: Dict) -> str:
        """Generate AI explanation for workforce decisions"""
        prompt = f"""
        Explain the following workforce optimization decision:

        Current Staffing: {json.dumps(staffing_data, indent=2)}
        Decision: {json.dumps(decision, indent=2)}

        Provide a clear explanation of why these shift adjustments are recommended, including efficiency gains and cost considerations.
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
                max_tokens=500
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Unable to generate explanation: {str(e)}"

    def generate_manager_summary(self, actions: List[Dict]) -> str:
        """Generate daily summary for managers"""
        prompt = f"""
        Create a daily operations summary for management based on these actions:
        {json.dumps(actions, indent=2)}

        Provide:
        1. Key decisions made
        2. Actions taken
        3. Results achieved
        4. Issues requiring attention
        5. Recommendations for tomorrow

        Keep it concise and business-focused.
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
                max_tokens=800
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Unable to generate summary: {str(e)}"

openai_service = OpenAIService()
