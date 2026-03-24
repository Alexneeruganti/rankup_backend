import mysql.connector

def seed_data():
    try:
        db = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='rankup'
        )
        cursor = db.cursor()

        # 10 Paragraph Questions (para_ques)
        paras = [
            ("Digital transformation is changing the way businesses operate. It involves integrating technology into all areas of a business, fundamentally changing how you deliver value to customers.", "What does digital transformation involve?", "Technology integration", "Cutting costs", "Hiring more staff", "Changing office hours", "A"),
            ("The ecosystem is a community of living organisms in conjunction with the nonliving components of their environment, interacting as a system.", "What defines an ecosystem?", "Only plants", "Living and nonliving interactions", "Only water bodies", "Desert regions", "B"),
            ("Robotics is an interdisciplinary branch of computer science and engineering. Robots are used in manufacturing, medicine, and space exploration.", "What is robotics a branch of?", "Finance", "Computer science and engineering", "Geology", "Art", "B"),
            ("Renewable energy comes from natural sources that are constantly replenished. Examples include solar, wind, and hydroelectric power.", "Which of these is a renewable energy source?", "Coal", "Natural Gas", "Solar", "Oil", "C"),
            ("Mindfulness is the psychological process of purposely bringing one's attention to experiences occurring in the present moment.", "What is mindfulness?", "Planning the future", "Present moment attention", "Sleeping", "Daydreaming", "B"),
            ("Cybersecurity is the practice of protecting systems, networks, and programs from digital attacks.", "What is the goal of cybersecurity?", "Attacking others", "Protecting digital systems", "Building websites", "Selling computers", "B"),
            ("The Great Wall of China is a series of fortifications that were built across the historical northern borders of ancient Chinese states.", "What was the Great Wall built for?", "Trade", "Fortifications", "Agriculture", "Tourism", "B"),
            ("Photosynthesis is a process used by plants and other organisms to convert light energy into chemical energy.", "What do plants convert in photosynthesis?", "Soil to water", "Light energy to chemical energy", "Wind to power", "Heat to cold", "B"),
            ("SpaceX is an American aerospace manufacturer and space transportation services company founded by Elon Musk.", "Who founded SpaceX?", "Jeff Bezos", "Elon Musk", "Bill Gates", "Tim Cook", "B"),
            ("Artificial Intelligence refers to the simulation of human intelligence in machines that are programmed to think like humans.", "What does AI simulate?", "Animal instincts", "Human intelligence", "Weather patterns", "Alien life", "B")
        ]

        for p, q, a, b, c, d, ans in paras:
            cursor.execute("INSERT INTO communication_exercises (type, paragraph, question, option_a, option_b, option_c, option_d, answer) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
                           ('para_ques', p, q, a, b, c, d, ans))

        # 15 Fill in the Blanks (blanks)
        blanks = [
            ("He _______ to the gym every morning.", "go", "goes", "going", "gone", "goes"),
            ("They _______ playing football when it started to rain.", "was", "were", "is", "am", "were"),
            ("I have _______ my keys in the car.", "leave", "left", "leaves", "leaving", "left"),
            ("She is the _______ girl in the class.", "smart", "smarter", "smartest", "smartly", "smartest"),
            ("We _______ stay at home if it rains.", "will", "would", "shall", "should", "will"),
            ("The cat _______ under the table.", "is sitting", "sit", "sits", "sitting", "is sitting"),
            ("You _______ visit the doctor if you feel sick.", "must", "can", "should", "might", "should"),
            ("Neither of the boys _______ present.", "was", "were", "are", "am", "was"),
            ("The sun _______ in the east.", "rise", "rises", "rising", "rose", "rises"),
            ("If I _______ a bird, I would fly.", "was", "were", "am", "be", "were"),
            ("He has been working here _______ 2010.", "for", "since", "from", "at", "since"),
            ("Look at _______ clouds!", "this", "that", "these", "those", "those"),
            ("Which is the _______ mountain in the world?", "high", "higher", "highest", "highly", "highest"),
            ("I don't like _______ coffee.", "much", "many", "some", "any", "any"),
            ("She _______ speak three languages fluently.", "can", "must", "might", "shall", "can")
        ]

        for q, a, b, c, d, ans in blanks:
            cursor.execute("INSERT INTO communication_exercises (type, paragraph, question, option_a, option_b, option_c, option_d, answer) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
                           ('blanks', None, q, a, b, c, d, ans))

        # 10 Speech to Text (speech_to_text)
        speech = [
            "Good morning, how are you today?",
            "Artificial intelligence is shaping our future.",
            "I enjoy learning new programming languages.",
            "The weather is very pleasant this evening.",
            "Consistency is the key to success.",
            "Please read the instructions carefully.",
            "Effective communication is a vital skill.",
            "Technology makes our lives easier.",
            "Practice makes a man perfect.",
            "Hard work always pays off in the end."
        ]

        for s in speech:
            cursor.execute("INSERT INTO communication_exercises (type, paragraph, question, option_a, option_b, option_c, option_d, answer) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
                           ('speech_to_text', 'Read clearly.', 'Speak the sentence shown below.', None, None, None, None, s))

        db.commit()
        print(f"Successfully seeded {len(paras)} paras, {len(blanks)} MCQs, and {len(speech)} speech items.")
    except Exception as e:
        print(f"Error seeding data: {e}")
    finally:
        if db.is_connected():
            cursor.close()
            db.close()

if __name__ == "__main__":
    seed_data()
