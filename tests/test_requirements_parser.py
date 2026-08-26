from app.agent.requirements_parser import parse_requirements


request = "I want a black leather shoe under ₹2,000 with a rating of 4"

requirements = parse_requirements(request)

print("Query:", requirements.query)
print("Max price:", requirements.max_price)
print("Min rating:", requirements.min_rating)