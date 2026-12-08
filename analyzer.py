from google import genai

class ActivityRiskAnalyzer:

    def __init__(self, api_key):
        self.client = genai.Client(api_key=api_key)

    def analyze(self, activity, forecast):
        temperature = forecast.temperature
        windspeed = forecast.windspeed
        rain = forecast.rain

        if rain is not None and rain > 5:
            return "Avoid"
        if temperature is  not None and temperature > 30:
            return "Risky"
        if windspeed is not None and windspeed > 35:
            return "Manageable"
        if rain and rain > 0:
            return "Manageable"
        return "Safe"
            
    def ai_analysis(self, activity, forecast):
        prompt = f""" You are a weather safety assistant.
        Activity: {activity}
        Temperature: {forecast.temperature}°C
        Wind Speed: {forecast.windspeed}km/h
        Rain: {forecast.rain}mm
        Ensure the rain has a value (0 if None or -) and temperature/wind speed are also valid numbers.
        1. Classify the risk (Safe, Manageable, Risky, Avoid)
        2. Explain why
        3. Suggest best time of day
        4. Give maximum 2 safety advices
        5. Provide a maximum of 3 packing checklist items for the activity based on the weather.

        Make every response short and clear.
        """

        try:
            response = self.client.models.generate_content(model="models/gemini-3.1-flash-lite",contents=prompt)
            try:
                return response.text
                
            except:
                return str(response)
        except Exception as e:
            return f"Error is {e}"
