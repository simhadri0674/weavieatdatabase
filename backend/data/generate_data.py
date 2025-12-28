# generate_data.py
import os

# Path to your data folder
DATA_FOLDER = "data"
os.makedirs(DATA_FOLDER, exist_ok=True)

# Simulated domains and content
domains = {
    "Technology_AI": "Artificial Intelligence (AI) is a branch of computer science that focuses on creating machines capable of intelligent behavior. AI includes machine learning, deep learning, natural language processing, computer vision, and robotics. AI is applied in healthcare, finance, self-driving cars, recommendation systems, and more.",
    "Health_Nutrition": "Nutrition is the study of nutrients and how the body uses them. Balanced diets include proteins, carbohydrates, fats, vitamins, and minerals. Regular exercise complements healthy eating. Poor nutrition can lead to obesity, diabetes, heart disease, and malnutrition.",
    "Space_Astronomy": "Astronomy is the scientific study of celestial objects, space, and the universe. The solar system includes the Sun, planets, moons, asteroids, and comets. Space exploration uses telescopes, satellites, and rovers to study planets, stars, and galaxies.",
    "Business_Finance": "Financial management involves budgeting, accounting, investment analysis, and risk management. Stocks, bonds, and loans are key instruments. Entrepreneurship combines innovation, leadership, and strategic thinking. Global economics studies trade, currency, inflation, and growth.",
    "History_Culture": "The Renaissance was a cultural movement emphasizing art, literature, science, and humanism. Ancient civilizations like Egypt, Mesopotamia, Greece, and Rome shaped law, architecture, and governance. World Wars reshaped global politics and societies. Industrialization transformed economies.",
    "Environment_Climate": "Climate change is caused by greenhouse gas emissions and deforestation. Renewable energy, conservation, and sustainable practices help mitigate environmental impact. Biodiversity is critical for ecosystem health, and conservation efforts protect endangered species.",
    "Sports": "Sports include football, basketball, cricket, tennis, and athletics. Regular exercise promotes physical fitness, teamwork, and discipline. Major sporting events like the Olympics and FIFA World Cup bring countries together and inspire athletes worldwide.",
    "Education": "Education is the process of learning knowledge and skills. It includes formal schooling, online courses, vocational training, and lifelong learning. Pedagogy, curriculum design, and educational psychology are critical for effective teaching.",
    "Psychology": "Psychology studies human behavior and mental processes. It includes cognitive, behavioral, developmental, and social psychology. Techniques like counseling, therapy, and research methods help understand mental health and human motivation.",
    "Politics_Governance": "Political science studies government systems, political behavior, public policy, and international relations. Democracies, monarchies, and authoritarian regimes have distinct governance models. Voting, legislation, and diplomacy shape societies.",
    # Add more domains for 50 files...
}

# Auto-generate files
for i, (domain, content) in enumerate(domains.items(), start=1):
    filename = f"doc{i}.txt"
    filepath = os.path.join(DATA_FOLDER, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"Domain: {domain}\n\n{content}\n")

print(f"{len(domains)} files generated in {DATA_FOLDER}")
