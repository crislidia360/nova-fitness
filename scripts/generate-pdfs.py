"""
NOVA Fitness -- PDF Product Generator
Generates all 3 digital products as professional PDFs.
"""

from fpdf import FPDF
import os

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "products")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# --- Reusable PDF Class ---
class NovaPDF(FPDF):
    ROSE_GOLD = (196, 149, 106)
    BLACK = (10, 10, 10)
    GRAY = (100, 100, 100)
    WHITE = (255, 255, 255)
    LIGHT_BG = (248, 246, 244)

    def header(self):
        if self.page_no() > 1:
            self.set_font("Helvetica", "B", 8)
            self.set_text_color(*self.GRAY)
            self.cell(0, 6, "NOVA FITNESS", align="L")
            self.cell(0, 6, f"Page {self.page_no()}", align="R", new_x="LMARGIN", new_y="NEXT")
            self.set_draw_color(*self.ROSE_GOLD)
            self.line(10, 14, 200, 14)
            self.ln(4)

    def cover_page(self, title, subtitle, description=""):
        self.add_page()
        self.set_fill_color(*self.BLACK)
        self.rect(0, 0, 210, 297, "F")
        self.ln(80)
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(*self.ROSE_GOLD)
        self.cell(0, 8, "NOVA FITNESS", align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(10)
        self.set_font("Helvetica", "B", 32)
        self.set_text_color(*self.WHITE)
        self.multi_cell(0, 14, title, align="C")
        self.ln(5)
        self.set_font("Helvetica", "", 14)
        self.set_text_color(*self.ROSE_GOLD)
        self.cell(0, 10, subtitle, align="C", new_x="LMARGIN", new_y="NEXT")
        if description:
            self.ln(10)
            self.set_font("Helvetica", "", 11)
            self.set_text_color(200, 200, 200)
            self.multi_cell(0, 7, description, align="C")
        self.ln(20)
        self.set_font("Helvetica", "I", 10)
        self.set_text_color(*self.GRAY)
        self.cell(0, 8, "By NOVA - AI-Powered Fitness Coach", align="C", new_x="LMARGIN", new_y="NEXT")
        self.cell(0, 8, "Train Smart. Live Bold.", align="C", new_x="LMARGIN", new_y="NEXT")

    def disclaimer_page(self):
        self.add_page()
        self.section_title("Important Disclaimer")
        self.body_text(
            "This guide is for informational and educational purposes only. It is not intended as medical advice, "
            "diagnosis, or treatment. Always consult a qualified healthcare professional before starting any exercise "
            "or nutrition program, especially if you have pre-existing health conditions, injuries, or concerns.\n\n"
            "NOVA is an AI-generated virtual fitness coach. All content in this guide has been created using artificial "
            "intelligence. The exercises, routines, and nutritional information presented are based on generally accepted "
            "fitness principles but have not been reviewed by a certified personal trainer or registered dietitian.\n\n"
            "If you experience pain, dizziness, shortness of breath, or discomfort during any exercise, stop immediately "
            "and consult a physician.\n\n"
            "By using this guide, you acknowledge that you are voluntarily participating in physical activity and assume "
            "all risks associated with such activity.\n\n"
            "Individual results may vary. The information provided does not guarantee specific outcomes."
        )

    def section_title(self, text):
        self.set_font("Helvetica", "B", 18)
        self.set_text_color(*self.BLACK)
        self.ln(5)
        self.cell(0, 12, text, new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(*self.ROSE_GOLD)
        self.set_line_width(0.8)
        self.line(10, self.get_y(), 80, self.get_y())
        self.ln(8)

    def sub_title(self, text):
        self.set_font("Helvetica", "B", 14)
        self.set_text_color(*self.BLACK)
        self.cell(0, 10, text, new_x="LMARGIN", new_y="NEXT")
        self.ln(3)

    def small_heading(self, text):
        self.set_font("Helvetica", "B", 11)
        self.set_text_color(*self.ROSE_GOLD)
        self.cell(0, 8, text, new_x="LMARGIN", new_y="NEXT")
        self.ln(2)

    def body_text(self, text):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(60, 60, 60)
        self.multi_cell(0, 6, text)
        self.ln(3)

    def bullet(self, text):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(60, 60, 60)
        x = self.get_x()
        self.cell(8, 6, "-")
        self.multi_cell(0, 6, text)
        self.ln(1)

    def exercise_entry(self, name, sets_reps, rest, form_cue):
        if self.get_y() > 260:
            self.add_page()
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(*self.BLACK)
        self.cell(80, 7, name)
        self.set_font("Helvetica", "", 10)
        self.set_text_color(*self.ROSE_GOLD)
        self.cell(40, 7, sets_reps)
        self.set_text_color(*self.GRAY)
        self.cell(0, 7, f"Rest: {rest}", new_x="LMARGIN", new_y="NEXT")
        self.set_font("Helvetica", "I", 9)
        self.set_text_color(120, 120, 120)
        self.cell(0, 5, f"Form: {form_cue}", new_x="LMARGIN", new_y="NEXT")
        self.ln(3)

    def recipe_entry(self, name, prep, cook, servings, ingredients, steps, storage):
        if self.get_y() > 220:
            self.add_page()
        self.sub_title(name)
        self.set_font("Helvetica", "", 9)
        self.set_text_color(*self.ROSE_GOLD)
        self.cell(0, 6, f"Prep: {prep} | Cook: {cook} | Servings: {servings}", new_x="LMARGIN", new_y="NEXT")
        self.ln(3)
        self.small_heading("Ingredients:")
        for ing in ingredients:
            self.bullet(ing)
        self.ln(2)
        self.small_heading("Instructions:")
        for i, step in enumerate(steps, 1):
            self.set_font("Helvetica", "", 10)
            self.set_text_color(60, 60, 60)
            self.multi_cell(0, 6, f"{i}. {step}")
            self.ln(1)
        self.ln(1)
        self.set_font("Helvetica", "I", 9)
        self.set_text_color(*self.GRAY)
        self.cell(0, 5, f"Storage: {storage}", new_x="LMARGIN", new_y="NEXT")
        self.ln(6)

    def final_page(self):
        self.add_page()
        self.set_fill_color(*self.BLACK)
        self.rect(0, 0, 210, 297, "F")
        self.ln(100)
        self.set_font("Helvetica", "B", 24)
        self.set_text_color(*self.WHITE)
        self.cell(0, 12, "NOVA FITNESS", align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(5)
        self.set_font("Helvetica", "", 14)
        self.set_text_color(*self.ROSE_GOLD)
        self.cell(0, 10, "Train Smart. Live Bold.", align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(15)
        self.set_font("Helvetica", "", 10)
        self.set_text_color(*self.GRAY)
        self.cell(0, 7, "NOVA is an AI-generated virtual fitness coach.", align="C", new_x="LMARGIN", new_y="NEXT")
        self.cell(0, 7, "All content is created using artificial intelligence.", align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(5)
        self.cell(0, 7, "novafitness.com", align="C", new_x="LMARGIN", new_y="NEXT")
        self.cell(0, 7, "@novafitness", align="C", new_x="LMARGIN", new_y="NEXT")


# =====================================================
# PRODUCT 1: THE 30-DAY GLOW UP
# =====================================================
def generate_30day_glow_up():
    pdf = NovaPDF()
    pdf.set_auto_page_break(auto=True, margin=20)

    # Cover
    pdf.cover_page("THE 30-DAY\nGLOW UP", "Your Complete Transformation Guide",
                   "4 weeks of progressive workouts, nutrition tips,\nand mindset coaching for women")

    # Disclaimer
    pdf.disclaimer_page()

    # Welcome
    pdf.add_page()
    pdf.section_title("Welcome to Your Glow Up")
    pdf.body_text(
        "Welcome! I'm NOVA, your AI-powered fitness coach, and I'm here to guide you through "
        "the next 30 days of your fitness journey.\n\n"
        "This isn't a crash program or an extreme challenge. The 30-Day Glow Up is a progressive, "
        "sustainable plan designed to build your strength, energy, and confidence -- one day at a time.\n\n"
        "Whether you're a complete beginner or getting back into fitness after a break, this program "
        "meets you where you are and grows with you."
    )
    pdf.sub_title("How This Program Works")
    pdf.bullet("4 workout days per week (Monday, Tuesday, Thursday, Friday)")
    pdf.bullet("30 minutes per session (including warm-up and cool-down)")
    pdf.bullet("Progressive difficulty: each week builds on the last")
    pdf.bullet("Rest days on Wednesday, Saturday, Sunday")
    pdf.bullet("No equipment needed -- just your body and a mat")
    pdf.ln(5)
    pdf.sub_title("What You'll Need")
    pdf.bullet("A yoga mat or soft surface")
    pdf.bullet("A sturdy chair (for tricep dips and step-ups)")
    pdf.bullet("Water bottle")
    pdf.bullet("Comfortable workout clothes")
    pdf.bullet("A timer or phone with stopwatch")
    pdf.ln(5)
    pdf.sub_title("How to Track Your Progress")
    pdf.body_text(
        "Don't rely on the scale alone. Track how you FEEL -- your energy levels, your sleep quality, "
        "your confidence. Take progress photos at the start, middle (Day 15), and end (Day 30). "
        "Notice how exercises that felt hard in Week 1 become manageable by Week 3. That's real progress."
    )

    # Mindset
    pdf.add_page()
    pdf.section_title("Mindset & Habits Foundation")
    pdf.body_text(
        "Before we touch a single exercise, let's talk about the thing that determines whether you'll "
        "actually finish this program: your mindset.\n\n"
        "Motivation fades. Habits stay. The goal isn't to feel pumped every day -- it's to show up "
        "even when you don't feel like it. That's where transformation happens."
    )
    pdf.sub_title("The 1% Improvement Mindset")
    pdf.body_text(
        "You don't need to be perfect. You need to be 1% better than yesterday. Some days that means "
        "crushing your workout. Other days it means doing a 10-minute walk instead of skipping entirely. "
        "Both count. Both matter. Consistency beats intensity every single time."
    )
    pdf.sub_title("5 Daily Habits to Build This Month")
    pdf.bullet("Hydration: Drink at least 8 glasses of water daily. Start your morning with a full glass.")
    pdf.bullet("Sleep: Aim for 7-9 hours. Sleep is when your body recovers and builds muscle.")
    pdf.bullet("Movement: Even on rest days, get 20+ minutes of walking or light stretching.")
    pdf.bullet("Nutrition: Focus on whole foods. Don't restrict -- add more protein and vegetables.")
    pdf.bullet("Gratitude: End each day by noting one thing your body did well. Reframe your relationship with fitness.")
    pdf.ln(5)
    pdf.sub_title("Setting Realistic Goals")
    pdf.body_text(
        "Write down 3 goals for the next 30 days. Make them specific and measurable:\n\n"
        "  - Instead of 'get fit' -> 'Complete all 4 workouts per week for 4 weeks'\n"
        "  - Instead of 'eat better' -> 'Eat a serving of vegetables with every lunch and dinner'\n"
        "  - Instead of 'lose weight' -> 'Feel stronger and more energetic by Day 30'\n\n"
        "Your goals should excite you, not terrify you."
    )

    # Nutrition
    pdf.add_page()
    pdf.section_title("Nutrition Guidelines")
    pdf.body_text(
        "This is NOT a diet plan. NOVA doesn't do restriction, calorie counting, or food guilt. "
        "Instead, here are general principles to fuel your workouts and support your goals.\n\n"
        "Remember: Consult a registered dietitian or healthcare provider for personalized nutrition advice."
    )
    pdf.sub_title("The Balanced Plate Model")
    pdf.bullet("1/4 plate PROTEIN: chicken, fish, eggs, tofu, legumes, Greek yogurt")
    pdf.bullet("1/4 plate COMPLEX CARBS: brown rice, sweet potato, quinoa, oats, whole grain bread")
    pdf.bullet("1/4 plate HEALTHY FATS: avocado, nuts, olive oil, seeds")
    pdf.bullet("1/4 plate VEGETABLES: leafy greens, broccoli, peppers, tomatoes, carrots")
    pdf.ln(3)
    pdf.sub_title("Pre-Workout Eating")
    pdf.body_text(
        "Eat a light snack 30-60 minutes before your workout. Good options: banana with peanut butter, "
        "a handful of trail mix, or a small smoothie. If you train first thing in the morning, "
        "even a banana or a few dates will help fuel your session."
    )
    pdf.sub_title("Post-Workout Eating")
    pdf.body_text(
        "Within 1-2 hours after your workout, eat a balanced meal with protein and carbs. This helps "
        "your muscles recover. Examples: chicken and rice bowl, protein smoothie with fruit, eggs on toast."
    )
    pdf.sub_title("Hydration")
    pdf.body_text(
        "Drink water throughout the day -- not just during workouts. A good rule: drink half your body "
        "weight (in pounds) in ounces of water. If you weigh 150 lbs, aim for 75 oz of water daily."
    )

    # Warmup and cooldown reference
    pdf.add_page()
    pdf.section_title("Warm-Up & Cool-Down Protocols")
    pdf.sub_title("Dynamic Warm-Up (5 minutes -- do before EVERY workout)")
    pdf.exercise_entry("Arm Circles", "15 each direction", "None", "Big controlled circles, forward then backward")
    pdf.exercise_entry("Leg Swings", "10 each leg", "None", "Hold a wall for balance, swing front to back")
    pdf.exercise_entry("Hip Circles", "10 each direction", "None", "Hands on hips, draw big circles")
    pdf.exercise_entry("Bodyweight Squats", "10 reps", "None", "Slow and controlled, full range of motion")
    pdf.exercise_entry("Inchworms", "5 reps", "None", "Walk hands out to plank, walk back, stand up")
    pdf.ln(5)
    pdf.sub_title("Static Cool-Down (5 minutes -- do after EVERY workout)")
    pdf.exercise_entry("Quad Stretch", "30 sec each leg", "None", "Stand on one foot, pull heel to glute")
    pdf.exercise_entry("Hamstring Stretch", "30 sec each leg", "None", "Seated, reach for toes with straight leg")
    pdf.exercise_entry("Hip Flexor Stretch", "30 sec each side", "None", "Low lunge position, push hips forward")
    pdf.exercise_entry("Chest Stretch", "30 sec", "None", "Clasp hands behind back, open chest")
    pdf.exercise_entry("Child's Pose", "60 sec", "None", "Knees wide, arms extended, breathe deeply")

    # --- WEEK 1 ---
    weeks = [
        {
            "num": 1, "name": "Foundation", "focus": "Learning the movements, building base fitness",
            "days": [
                {"name": "Day 1 -- Lower Body", "exercises": [
                    ("Bodyweight Squats", "3 x 10", "45 sec", "Feet shoulder-width, chest up, knees track over toes"),
                    ("Glute Bridges", "3 x 12", "45 sec", "Squeeze glutes at the top, hold 1 second"),
                    ("Forward Lunges", "3 x 8 each leg", "45 sec", "Step forward, lower until both knees at 90 degrees"),
                    ("Wall Sits", "3 x 20 sec", "45 sec", "Back flat against wall, thighs parallel to floor"),
                    ("Calf Raises", "3 x 15", "30 sec", "Rise onto toes, slow lower"),
                    ("Donkey Kicks", "3 x 10 each leg", "30 sec", "Keep core tight, squeeze glute at top"),
                ]},
                {"name": "Day 2 -- Upper Body + Core", "exercises": [
                    ("Modified Push-Ups (knees)", "3 x 8", "45 sec", "Hands wider than shoulders, lower chest to floor"),
                    ("Tricep Dips (chair)", "3 x 8", "45 sec", "Fingers forward, elbows point back"),
                    ("Plank Hold", "3 x 20 sec", "45 sec", "Straight line from head to heels, engage core"),
                    ("Dead Bugs", "3 x 8 each side", "45 sec", "Lower back stays pressed into floor"),
                    ("Arm Circles", "3 x 15 each direction", "30 sec", "Keep arms straight, controlled circles"),
                    ("Bird Dogs", "3 x 8 each side", "30 sec", "Extend opposite arm and leg, keep hips level"),
                ]},
                {"name": "Day 3 -- Full Body", "exercises": [
                    ("Squats", "3 x 10", "45 sec", "Full range of motion, control the descent"),
                    ("Modified Push-Ups", "3 x 8", "45 sec", "Chest touches the ground each rep"),
                    ("Glute Bridges", "3 x 12", "45 sec", "Drive through heels"),
                    ("Plank Shoulder Taps", "3 x 8 each side", "45 sec", "Minimize hip rotation"),
                    ("Lunges", "3 x 8 each leg", "45 sec", "Keep torso upright"),
                    ("Bicycle Crunches", "3 x 10 each side", "30 sec", "Touch elbow to opposite knee"),
                ]},
                {"name": "Day 4 -- Cardio + Core", "exercises": [
                    ("Jumping Jacks", "3 x 20", "30 sec", "Land softly, full arm extension"),
                    ("High Knees (march in place)", "3 x 15 each leg", "30 sec", "Drive knees up to hip height"),
                    ("Mountain Climbers (slow)", "3 x 8 each leg", "45 sec", "Keep hips level, drive knees to chest"),
                    ("Leg Raises", "3 x 10", "45 sec", "Lower legs slowly, don't arch your back"),
                    ("Flutter Kicks", "3 x 15 each leg", "30 sec", "Lower back stays on the floor"),
                    ("Plank Hold", "3 x 25 sec", "45 sec", "Breathe steadily, squeeze everything"),
                ]},
            ]
        },
        {
            "num": 2, "name": "Build", "focus": "Increasing reps and adding complexity",
            "days": [
                {"name": "Day 1 -- Lower Body", "exercises": [
                    ("Squats", "3 x 12", "40 sec", "Add a 2-second pause at the bottom"),
                    ("Single-Leg Glute Bridges", "3 x 10 each leg", "40 sec", "One foot planted, other leg extended"),
                    ("Reverse Lunges", "3 x 10 each leg", "40 sec", "Step back, drop knee toward floor"),
                    ("Sumo Squats", "3 x 12", "40 sec", "Wide stance, toes pointed out, chest up"),
                    ("Step-Ups (chair)", "3 x 8 each leg", "40 sec", "Drive through top foot, full extension"),
                    ("Fire Hydrants", "3 x 12 each leg", "30 sec", "Open hip to the side, squeeze at top"),
                    ("Wall Sit", "3 x 30 sec", "40 sec", "Thighs parallel to the ground"),
                ]},
                {"name": "Day 2 -- Upper Body + Core", "exercises": [
                    ("Push-Ups (full or modified)", "3 x 10", "40 sec", "Try at least 3 full push-ups, modify the rest"),
                    ("Tricep Dips", "3 x 10", "40 sec", "Go deeper -- 90 degree elbow bend"),
                    ("Plank Shoulder Taps", "3 x 10 each side", "40 sec", "Wider feet for stability"),
                    ("Superman Hold", "3 x 15 sec", "40 sec", "Lift arms and legs, squeeze back muscles"),
                    ("Russian Twists", "3 x 12 each side", "30 sec", "Lean back slightly, rotate from core"),
                    ("Dead Bugs", "3 x 10 each side", "30 sec", "Slow and controlled, breathe out on extension"),
                ]},
                {"name": "Day 3 -- Full Body", "exercises": [
                    ("Sumo Squats", "3 x 12", "40 sec", "Deep squat, drive through heels"),
                    ("Push-Ups", "3 x 10", "40 sec", "Full range of motion"),
                    ("Curtsy Lunges", "3 x 10 each leg", "40 sec", "Cross behind, lower straight down"),
                    ("Plank Hold", "3 x 30 sec", "40 sec", "Perfect form, no sagging"),
                    ("Glute Bridges", "3 x 15", "30 sec", "Add a 3-second squeeze at top"),
                    ("Bicycle Crunches", "3 x 12 each side", "30 sec", "Slow and controlled"),
                    ("Inchworms", "3 x 6", "40 sec", "Walk out to plank, hold 2 sec, walk back"),
                ]},
                {"name": "Day 4 -- Cardio + Core", "exercises": [
                    ("Jumping Jacks", "3 x 25", "30 sec", "Increase speed while keeping form"),
                    ("High Knees", "3 x 20 each leg", "30 sec", "Pump your arms, drive knees high"),
                    ("Skaters", "3 x 10 each side", "30 sec", "Lateral jump, land softly on one leg"),
                    ("Mountain Climbers", "3 x 10 each leg", "40 sec", "Faster pace than Week 1"),
                    ("Leg Raises", "3 x 12", "40 sec", "Control on the way down"),
                    ("Plank Jacks", "3 x 10", "40 sec", "Jump feet wide and back in plank position"),
                    ("Flutter Kicks", "3 x 20 each leg", "30 sec", "Keep core braced throughout"),
                ]},
            ]
        },
        {
            "num": 3, "name": "Push", "focus": "Higher intensity, less rest, more reps",
            "days": [
                {"name": "Day 1 -- Lower Body", "exercises": [
                    ("Jump Squats", "3 x 10", "40 sec", "Land softly, immediately lower into next squat"),
                    ("Bulgarian Split Squats (chair)", "3 x 8 each leg", "40 sec", "Rear foot elevated, lower slowly"),
                    ("Glute Bridge March", "3 x 10 each leg", "35 sec", "Bridge up, alternate lifting knees"),
                    ("Walking Lunges", "3 x 10 each leg", "35 sec", "Step forward continuously, chest up"),
                    ("Sumo Squat Pulses", "3 x 15", "35 sec", "Small bounces at the bottom of the squat"),
                    ("Single-Leg Calf Raises", "3 x 12 each", "30 sec", "Full range of motion, hold balance"),
                    ("Donkey Kick Pulses", "3 x 15 each leg", "30 sec", "Small pulses at the top, squeeze glute"),
                ]},
                {"name": "Day 2 -- Upper Body + Core", "exercises": [
                    ("Push-Ups (full)", "4 x 8", "35 sec", "Aim for all full push-ups, modify last 2 if needed"),
                    ("Diamond Push-Ups", "3 x 6", "40 sec", "Hands close together, elbows tight to body"),
                    ("Tricep Dips", "3 x 12", "35 sec", "Full range of motion, don't shrug shoulders"),
                    ("Pike Push-Ups", "3 x 6", "40 sec", "Hips high, lower head toward floor"),
                    ("V-Ups", "3 x 8", "40 sec", "Reach hands toward toes at the top"),
                    ("Side Plank", "3 x 20 sec each side", "30 sec", "Stack feet or stagger, hip up"),
                    ("Hollow Body Hold", "3 x 15 sec", "35 sec", "Arms overhead, lower back pressed down"),
                ]},
                {"name": "Day 3 -- Full Body", "exercises": [
                    ("Squat to Press (arms up)", "3 x 12", "35 sec", "Squat down, press arms overhead as you stand"),
                    ("Push-Ups", "3 x 10", "35 sec", "Chest to floor every rep"),
                    ("Reverse Lunges", "3 x 12 each leg", "35 sec", "Add a knee drive at the top"),
                    ("Superman", "3 x 10", "35 sec", "Hold top position for 2 seconds"),
                    ("Plank to Push-Up", "3 x 6 each arm", "40 sec", "From forearms to hands, alternate leading arm"),
                    ("Glute Bridges", "4 x 12", "30 sec", "3-second squeeze at top each rep"),
                    ("Mountain Climbers", "3 x 12 each leg", "30 sec", "Fast and controlled"),
                ]},
                {"name": "Day 4 -- Cardio + Core", "exercises": [
                    ("Burpees (modified)", "3 x 8", "45 sec", "Step back instead of jumping if needed"),
                    ("High Knees", "3 x 25 each leg", "30 sec", "Sprint pace, pump arms"),
                    ("Skaters", "3 x 12 each side", "30 sec", "Wider jumps, deeper landings"),
                    ("Bicycle Crunches", "3 x 15 each side", "30 sec", "Slow and controlled, full rotation"),
                    ("Plank Jacks", "3 x 15", "30 sec", "Maintain plank form throughout"),
                    ("Toe Touches", "3 x 12", "30 sec", "Legs straight up, reach for toes"),
                    ("Jumping Jacks", "3 x 30", "30 sec", "Maximum effort on every rep"),
                ]},
            ]
        },
        {
            "num": 4, "name": "Peak", "focus": "Maximum effort, testing your limits",
            "days": [
                {"name": "Day 1 -- Lower Body", "exercises": [
                    ("Jump Squats", "4 x 12", "35 sec", "Explosive jump, soft landing, right back down"),
                    ("Bulgarian Split Squats", "3 x 10 each leg", "35 sec", "Full depth, controlled pace"),
                    ("Single-Leg Glute Bridges", "3 x 12 each", "35 sec", "Full extension, hard squeeze at top"),
                    ("Walking Lunges", "3 x 12 each leg", "30 sec", "Continuous movement, stay low"),
                    ("Wall Sit", "3 x 45 sec", "40 sec", "Thighs parallel, breathe through it"),
                    ("Fire Hydrant Circles", "3 x 10 each leg", "30 sec", "Draw circles with your knee"),
                    ("Calf Raise Holds", "3 x 10 (3s hold)", "30 sec", "Rise up, hold 3 seconds, lower slowly"),
                ]},
                {"name": "Day 2 -- Upper Body + Core", "exercises": [
                    ("Push-Ups", "4 x 10", "35 sec", "Full push-ups, perfect form every rep"),
                    ("Diamond Push-Ups", "3 x 8", "40 sec", "Lower slowly, explode up"),
                    ("Pike Push-Ups", "3 x 8", "40 sec", "Deep range of motion"),
                    ("Tricep Dips", "4 x 12", "30 sec", "Go deep, control the movement"),
                    ("V-Ups", "3 x 10", "35 sec", "Full extension top and bottom"),
                    ("Side Plank Dips", "3 x 10 each side", "30 sec", "Dip hip down and back up"),
                    ("Reverse Crunches", "3 x 12", "30 sec", "Lift hips off the floor using lower abs"),
                ]},
                {"name": "Day 3 -- Full Body", "exercises": [
                    ("Burpees (full)", "3 x 10", "45 sec", "Chest to floor, explosive jump"),
                    ("Squat to Press", "3 x 15", "35 sec", "Reach arms high overhead at top"),
                    ("Push-Ups", "3 x 12", "35 sec", "Every rep touches the floor"),
                    ("Curtsy Lunges", "3 x 12 each leg", "30 sec", "Deep cross-behind, drive up strong"),
                    ("Plank to Push-Up", "3 x 8 each arm", "35 sec", "Don't rotate hips"),
                    ("Glute Bridge Hold", "3 x 30 sec", "30 sec", "Hold at the top, squeeze hard"),
                    ("Bear Crawl", "3 x 10 steps each side", "35 sec", "Knees hover 1 inch off ground"),
                ]},
                {"name": "Day 4 -- Cardio + Core", "exercises": [
                    ("Burpees", "4 x 10", "40 sec", "Full burpees with push-up and jump"),
                    ("Tuck Jumps", "3 x 8", "40 sec", "Knees to chest, land softly"),
                    ("Speed Skaters", "3 x 15 each side", "30 sec", "Max width, max speed"),
                    ("Mountain Climbers", "3 x 15 each leg", "30 sec", "Sprint pace"),
                    ("Hollow Body Hold", "3 x 20 sec", "35 sec", "Arms and legs extended, back flat"),
                    ("Russian Twists", "3 x 15 each side", "30 sec", "Fast rotation, feet off the floor"),
                    ("Plank Hold", "3 x 45 sec", "30 sec", "Final plank -- give it everything"),
                ]},
            ]
        }
    ]

    for week in weeks:
        pdf.add_page()
        pdf.section_title(f"Week {week['num']}: {week['name']}")
        pdf.body_text(f"Focus: {week['focus']}\n\nThis week you'll train 4 days with rest on Wednesday, Saturday, and Sunday. Complete the dynamic warm-up before each workout and the static cool-down after.")
        for day in week["days"]:
            if pdf.get_y() > 200:
                pdf.add_page()
            pdf.sub_title(day["name"])
            pdf.small_heading("Warm-Up: 5 min dynamic warm-up (see page 8)")
            for ex in day["exercises"]:
                pdf.exercise_entry(*ex)
            pdf.small_heading("Cool-Down: 5 min static stretches (see page 8)")
            pdf.ln(5)

    # Progress Tracking
    pdf.add_page()
    pdf.section_title("Progress Tracking")
    pdf.body_text(
        "Use this template at the start of each week to check in with yourself. "
        "Remember: progress isn't just about numbers -- it's about how you feel."
    )
    for week_num in range(1, 5):
        pdf.sub_title(f"Week {week_num} Check-In")
        pdf.bullet(f"Date: _______________")
        pdf.bullet(f"Workouts completed this week: ___ / 4")
        pdf.bullet(f"Energy level (1-10): ___")
        pdf.bullet(f"Sleep quality (1-10): ___")
        pdf.bullet(f"Mood (1-10): ___")
        pdf.bullet(f"Hardest workout: _______________")
        pdf.bullet(f"Biggest win: _______________")
        pdf.bullet(f"One thing to improve next week: _______________")
        pdf.ln(5)

    # What's Next
    pdf.add_page()
    pdf.section_title("Congratulations!")
    pdf.body_text(
        "You did it! 30 days. 16 workouts. Countless reps. And most importantly -- you showed up "
        "for yourself, day after day.\n\n"
        "The glow up isn't just physical. It's the confidence of knowing you can set a goal and "
        "follow through. That's a skill that transfers to everything in your life.\n\n"
        "So what's next?"
    )
    pdf.sub_title("Keep the Momentum Going")
    pdf.bullet("Repeat the program with higher reps or shorter rest periods")
    pdf.bullet("Try NOVA's Home Workout Bible -- 50 exercises, 12 new routines, a monthly calendar")
    pdf.bullet("Level up your nutrition with Meal Prep Mastery -- 28 recipes, 4 weeks of meal plans")
    pdf.bullet("Follow @novafitness on Instagram and TikTok for daily tips")
    pdf.bullet("Visit novafitness.com for free articles and resources")
    pdf.ln(5)
    pdf.body_text(
        "Remember: this is just the beginning. The habits you built in 30 days can last a lifetime.\n\n"
        "Train smart. Live bold.\n\n-- NOVA"
    )

    # Final page
    pdf.final_page()

    path = os.path.join(OUTPUT_DIR, "30-day-glow-up.pdf")
    pdf.output(path)
    print(f"Generated: {path} ({pdf.page_no()} pages)")


# =====================================================
# PRODUCT 2: MEAL PREP MASTERY
# =====================================================
def generate_meal_prep():
    pdf = NovaPDF()
    pdf.set_auto_page_break(auto=True, margin=20)

    pdf.cover_page("MEAL PREP\nMASTERY", "4 Weeks of Simple, Delicious Meal Plans",
                   "28 recipes, weekly grocery lists, and a simplified macro guide\nfor active women")
    pdf.disclaimer_page()

    # Intro
    pdf.add_page()
    pdf.section_title("Welcome to Meal Prep Mastery")
    pdf.body_text(
        "Healthy eating doesn't have to be complicated, expensive, or time-consuming. "
        "Meal Prep Mastery gives you a simple system: one prep day, one grocery list, "
        "seven days of meals sorted.\n\n"
        "Each week includes 7 recipes designed to be:\n"
        "- Made with accessible, affordable ingredients\n"
        "- Prepped in bulk on Sunday in about 2 hours\n"
        "- Stored safely for the whole week\n"
        "- Balanced in protein, carbs, and fats\n\n"
        "This is NOT a diet. There's no calorie counting, no food guilt, and no restriction. "
        "Just real food that fuels an active life."
    )

    # Macro Guide
    pdf.add_page()
    pdf.section_title("Simplified Macro Guide")
    pdf.body_text(
        "Macros -- protein, carbohydrates, and fats -- are the three main nutrients your body needs. "
        "You don't need to track every gram. Instead, use the hand method to estimate portions."
    )
    pdf.sub_title("The Hand Method")
    pdf.bullet("PROTEIN (palm-sized): A serving of protein is about the size of your palm. Examples: chicken breast, fish fillet, tofu block, 2 eggs.")
    pdf.bullet("CARBS (fist-sized): A serving of carbs is about the size of your fist. Examples: cooked rice, sweet potato, oatmeal, fruit.")
    pdf.bullet("FATS (thumb-sized): A serving of fat is about the size of your thumb. Examples: olive oil, nut butter, avocado quarter, cheese.")
    pdf.bullet("VEGETABLES (two handfuls): Load up. Two cupped handfuls of veggies at every meal. Examples: leafy greens, broccoli, peppers, tomatoes.")
    pdf.ln(3)
    pdf.sub_title("General Guidelines for Active Women")
    pdf.body_text(
        "Aim for 3-4 meals per day, each with a balance of protein, carbs, fats, and vegetables. "
        "Eat more on training days, slightly less on rest days. Stay hydrated. Listen to your body.\n\n"
        "These are general guidelines -- not medical or dietary advice. For personalized nutrition "
        "plans, consult a registered dietitian."
    )

    # WEEKS OF RECIPES
    weeks_data = [
        {
            "num": 1, "theme": "Getting Started",
            "grocery": "Produce: broccoli, bell peppers, spinach, bananas, berries, sweet potatoes, onions, garlic\nProtein: chicken breast (2 lbs), eggs (1 dozen), ground turkey (1 lb), salmon fillets (2), Greek yogurt\nPantry: oats, quinoa, olive oil, soy sauce, honey, rice, canned black beans\nDairy: shredded cheese, milk",
            "recipes": [
                ("Honey Garlic Chicken Stir-Fry", "10 min", "15 min", "4",
                 ["1 lb chicken breast, diced", "2 cups broccoli florets", "1 bell pepper, sliced", "3 tbsp soy sauce", "2 tbsp honey", "2 cloves garlic, minced", "1 tbsp olive oil", "2 cups cooked rice"],
                 ["Heat oil in a large pan over medium-high heat.", "Cook chicken until golden, about 5-6 minutes.", "Add broccoli and bell pepper, cook 3-4 minutes.", "Mix soy sauce, honey, and garlic. Pour over chicken and veggies.", "Serve over rice."],
                 "Fridge: 4 days. Reheat in microwave 2 min."),
                ("Overnight Oats", "5 min", "0 min (overnight)", "4",
                 ["2 cups rolled oats", "2 cups milk", "1 cup Greek yogurt", "2 tbsp honey", "1 cup mixed berries", "2 tbsp chia seeds (optional)"],
                 ["Mix oats, milk, yogurt, and honey in a bowl.", "Divide into 4 jars or containers.", "Top with berries.", "Refrigerate overnight (at least 6 hours)."],
                 "Fridge: 4 days. Eat cold or microwave 1 min."),
                ("Turkey Lettuce Wraps", "10 min", "10 min", "4",
                 ["1 lb ground turkey", "1 tbsp soy sauce", "1 tsp garlic powder", "1 tsp ginger powder", "Large lettuce leaves (butter or romaine)", "Diced cucumber and carrot for topping"],
                 ["Brown ground turkey in a pan over medium heat.", "Add soy sauce, garlic powder, and ginger. Cook 2 more minutes.", "Spoon turkey mixture into lettuce leaves.", "Top with cucumber and carrot."],
                 "Store turkey filling in fridge 3 days. Assemble when eating."),
                ("Quinoa Power Bowl", "5 min", "20 min", "4",
                 ["1 cup quinoa", "1 can black beans, drained", "1 cup corn (frozen is fine)", "1 bell pepper, diced", "Juice of 1 lime", "1 tsp cumin", "Salt to taste"],
                 ["Cook quinoa per package instructions.", "Mix cooked quinoa with beans, corn, and bell pepper.", "Season with lime juice, cumin, and salt.", "Divide into 4 containers."],
                 "Fridge: 4 days. Eat cold or warm."),
                ("Baked Salmon with Roasted Veggies", "10 min", "20 min", "2",
                 ["2 salmon fillets", "2 cups sweet potato, cubed", "1 cup broccoli florets", "2 tbsp olive oil", "Salt, pepper, garlic powder"],
                 ["Preheat oven to 400F (200C).", "Toss sweet potato and broccoli with olive oil and seasoning on a sheet pan.", "Place salmon fillets on the same pan.", "Bake 18-20 minutes until salmon flakes easily."],
                 "Fridge: 3 days. Reheat gently to avoid drying out salmon."),
                ("Egg Muffins", "10 min", "20 min", "6 muffins",
                 ["6 eggs", "1/2 cup diced bell pepper", "1/4 cup shredded cheese", "1/4 cup spinach, chopped", "Salt and pepper"],
                 ["Preheat oven to 375F (190C). Grease a muffin tin.", "Whisk eggs with salt and pepper.", "Divide veggies and cheese into muffin cups.", "Pour egg mixture over the top.", "Bake 18-20 minutes until set."],
                 "Fridge: 4 days. Freezer: 1 month. Reheat 30-45 sec."),
                ("Greek Yogurt Parfait", "5 min", "0 min", "2",
                 ["2 cups Greek yogurt", "1 cup granola", "1 cup mixed berries", "2 tbsp honey"],
                 ["Layer yogurt in two jars or bowls.", "Add a layer of granola.", "Top with berries and drizzle honey.", "Keep granola separate if prepping ahead to maintain crunch."],
                 "Fridge: 2 days (granola stored separately)."),
            ]
        },
        {
            "num": 2, "theme": "Building Variety",
            "grocery": "Produce: zucchini, bell peppers, broccoli, avocado, spinach, bananas, lemon, onion, garlic\nProtein: beef strips (1 lb), chicken breast (1.5 lbs), shrimp (1 lb), eggs, protein powder\nPantry: rice, tortillas, soy sauce, canned beans, peanut butter, oats, olive oil\nDairy: cheese, milk, Greek yogurt",
            "recipes": [
                ("Beef and Broccoli", "10 min", "15 min", "4",
                 ["1 lb beef strips", "3 cups broccoli florets", "3 tbsp soy sauce", "1 tbsp honey", "2 cloves garlic", "1 tbsp olive oil", "Cooked rice for serving"],
                 ["Sear beef strips in hot oil for 2-3 minutes. Remove.", "Cook broccoli in the same pan for 3 minutes.", "Return beef, add soy sauce, honey, and garlic.", "Toss together and serve over rice."],
                 "Fridge: 3 days. Reheat in microwave or pan."),
                ("Smoothie Prep Packs", "15 min", "0 min", "5 packs",
                 ["5 bananas", "2.5 cups spinach", "2.5 cups frozen berries", "5 tbsp peanut butter", "5 scoops protein powder (optional)"],
                 ["Place one banana, 1/2 cup spinach, 1/2 cup berries, 1 tbsp PB, and 1 scoop protein in each bag.", "Freeze flat.", "When ready: blend one pack with 1 cup milk or water."],
                 "Freezer: 2 weeks. Blend from frozen."),
                ("Chicken Burrito Bowl", "10 min", "15 min", "4",
                 ["1.5 lbs chicken breast", "1 can black beans", "1 cup rice, cooked", "1 bell pepper, diced", "1/2 avocado per serving", "Salsa, lime, salt"],
                 ["Season and cook chicken in a pan until done. Slice.", "Prepare rice and warm beans.", "Assemble bowls: rice, beans, chicken, pepper.", "Top with avocado and salsa when serving."],
                 "Fridge: 4 days. Add avocado fresh when eating."),
                ("Sweet Potato Black Bean Bowl", "10 min", "25 min", "4",
                 ["2 large sweet potatoes, cubed", "1 can black beans", "1 tsp cumin", "1 tsp chili powder", "2 tbsp olive oil", "Lime, cilantro for topping"],
                 ["Roast sweet potato cubes at 400F for 20-25 min.", "Warm black beans with cumin and chili powder.", "Combine in bowls.", "Top with lime juice and cilantro."],
                 "Fridge: 4 days."),
                ("Shrimp Fried Rice", "10 min", "10 min", "4",
                 ["1 lb shrimp, peeled", "3 cups cooked rice (day-old is best)", "2 eggs", "1 cup frozen peas and carrots", "3 tbsp soy sauce", "1 tbsp sesame oil"],
                 ["Cook shrimp in sesame oil until pink, 2-3 min. Remove.", "Scramble eggs in the same pan.", "Add rice and frozen veggies, stir-fry 3-4 min.", "Return shrimp, add soy sauce, toss."],
                 "Fridge: 3 days. Reheat in pan for best texture."),
                ("Protein Pancakes", "5 min", "10 min", "8 pancakes",
                 ["2 bananas", "4 eggs", "1/2 cup oats", "1 scoop protein powder", "1/2 tsp cinnamon"],
                 ["Blend all ingredients until smooth.", "Cook on a non-stick pan over medium heat.", "Flip when bubbles form, cook 1-2 min more."],
                 "Fridge: 3 days. Freezer: 2 weeks. Toast to reheat."),
                ("Mason Jar Salad", "15 min", "0 min", "4 jars",
                 ["Dressing (olive oil + lemon juice) at the bottom", "1 can chickpeas", "1 cup cherry tomatoes", "1 cucumber, diced", "2 cups spinach on top", "Feta cheese (optional)"],
                 ["Layer in mason jars: dressing first, then chickpeas, tomatoes, cucumber.", "Pack spinach on top (keeps it dry).", "Add feta if desired.", "Shake and pour into a bowl when ready to eat."],
                 "Fridge: 4 days. Don't shake until eating."),
            ]
        },
        {
            "num": 3, "theme": "Flavor Boost",
            "grocery": "Produce: zucchini, bell peppers, spinach, avocado, lemon, garlic, onion, tomatoes\nProtein: chicken breast (1.5 lbs), ground turkey (1 lb), canned tuna (3 cans), cottage cheese, chickpeas\nPantry: coconut milk, curry paste, pasta, oats, dates, almonds, wraps\nDairy: mozzarella, Greek yogurt",
            "recipes": [
                ("Lemon Herb Chicken", "10 min", "20 min", "4",
                 ["1.5 lbs chicken breast", "Juice of 2 lemons", "2 tbsp olive oil", "2 cloves garlic", "1 tsp dried oregano", "1 tsp dried thyme", "Salt and pepper"],
                 ["Marinate chicken in lemon juice, oil, garlic, and herbs for 15+ min.", "Bake at 400F for 18-22 min until internal temp is 165F.", "Let rest 5 min before slicing.", "Pair with rice and roasted vegetables."],
                 "Fridge: 4 days. Slice before storing for easy use."),
                ("Energy Bites (No-Bake)", "15 min", "0 min", "15 bites",
                 ["1 cup oats", "1/2 cup peanut butter", "1/3 cup honey", "1/2 cup chocolate chips or cacao nibs", "2 tbsp chia seeds", "1 tsp vanilla"],
                 ["Mix all ingredients in a bowl.", "Refrigerate 30 minutes.", "Roll into 15 small balls.", "Store in an airtight container."],
                 "Fridge: 1 week. Freezer: 1 month."),
                ("Turkey Meatballs with Zucchini Noodles", "15 min", "20 min", "4",
                 ["1 lb ground turkey", "1/3 cup breadcrumbs", "1 egg", "2 cloves garlic", "1 tsp Italian seasoning", "3 medium zucchini", "1 cup marinara sauce"],
                 ["Mix turkey, breadcrumbs, egg, garlic, and seasoning. Form into meatballs.", "Bake at 400F for 18-20 min.", "Spiralize zucchini (or use a peeler for ribbons).", "Warm marinara and toss with zucchini noodles and meatballs."],
                 "Fridge: 3 days. Store meatballs and noodles separately."),
                ("Chickpea Curry", "10 min", "20 min", "4",
                 ["2 cans chickpeas", "1 can coconut milk", "2 tbsp curry paste", "1 cup spinach", "1 onion, diced", "2 cloves garlic", "Cooked rice for serving"],
                 ["Saute onion and garlic in a pot until soft.", "Add curry paste, stir 1 minute.", "Add chickpeas and coconut milk. Simmer 15 minutes.", "Stir in spinach until wilted. Serve over rice."],
                 "Fridge: 4 days. Freezer: 1 month. Reheat on stove."),
                ("Tuna Avocado Wrap", "5 min", "0 min", "2",
                 ["2 cans tuna, drained", "1 avocado, mashed", "Juice of 1 lemon", "Salt and pepper", "2 large wraps", "Lettuce leaves"],
                 ["Mix tuna with mashed avocado and lemon juice.", "Season with salt and pepper.", "Place lettuce on wrap, add tuna mixture, roll tightly."],
                 "Make fresh. Tuna mix keeps 2 days in fridge."),
                ("Cottage Cheese Bowl", "5 min", "0 min", "1",
                 ["1 cup cottage cheese", "1/2 cup berries", "2 tbsp granola", "1 tbsp honey", "Cinnamon to taste"],
                 ["Scoop cottage cheese into a bowl.", "Top with berries, granola, honey, and cinnamon."],
                 "Assemble fresh. Cottage cheese keeps 5 days."),
                ("Stuffed Bell Peppers", "15 min", "25 min", "4",
                 ["4 bell peppers, tops cut and seeded", "1/2 lb ground turkey, cooked", "1 cup cooked rice", "1 cup marinara sauce", "1/2 cup shredded mozzarella", "1 tsp Italian seasoning"],
                 ["Mix cooked turkey, rice, half the marinara, and seasoning.", "Stuff mixture into bell peppers.", "Place in a baking dish, top with remaining sauce and cheese.", "Bake at 375F for 25 minutes."],
                 "Fridge: 4 days. Reheat in oven or microwave."),
            ]
        },
        {
            "num": 4, "theme": "Master Level",
            "grocery": "Produce: broccoli, bell peppers, cabbage, carrots, garlic, ginger, bananas, spinach, lemon\nProtein: chicken thighs (1.5 lbs), salmon (2 fillets), eggs, lentils (dried or canned)\nPantry: teriyaki sauce, rice, tortillas, peanut butter, noodles, oats, protein powder, honey\nDairy: cheese, Greek yogurt",
            "recipes": [
                ("Teriyaki Chicken", "10 min", "15 min", "4",
                 ["1.5 lbs chicken thighs, sliced", "1/3 cup teriyaki sauce", "1 tbsp sesame oil", "2 cups broccoli", "Cooked rice", "Sesame seeds for garnish"],
                 ["Cook chicken in sesame oil until done, 5-6 min.", "Add broccoli, cook 3 more minutes.", "Pour teriyaki sauce over, toss.", "Serve over rice with sesame seeds."],
                 "Fridge: 4 days."),
                ("Banana Protein Muffins", "10 min", "18 min", "12 muffins",
                 ["3 ripe bananas", "2 cups oats", "2 scoops protein powder", "2 eggs", "1/4 cup honey", "1 tsp baking powder", "1 tsp cinnamon"],
                 ["Blend all ingredients until smooth.", "Pour into greased muffin tin.", "Bake at 350F for 16-18 minutes.", "Let cool before removing."],
                 "Fridge: 4 days. Freezer: 1 month."),
                ("Mediterranean Bowl", "10 min", "0 min (if using precooked grain)", "4",
                 ["2 cups cooked quinoa or rice", "1 can chickpeas", "1 cup cherry tomatoes, halved", "1 cucumber, diced", "1/4 cup feta cheese", "Olive oil, lemon juice, salt"],
                 ["Divide quinoa into 4 containers.", "Top each with chickpeas, tomatoes, cucumber, and feta.", "Drizzle with olive oil and lemon juice.", "Season with salt."],
                 "Fridge: 4 days."),
                ("Red Lentil Soup", "10 min", "25 min", "6 servings",
                 ["1.5 cups red lentils", "1 onion, diced", "2 carrots, diced", "3 cloves garlic", "1 tsp cumin", "4 cups vegetable broth", "Juice of 1 lemon"],
                 ["Saute onion, carrot, and garlic until soft.", "Add lentils, cumin, and broth. Bring to a boil.", "Simmer 20 minutes until lentils are tender.", "Blend partially for texture, add lemon juice."],
                 "Fridge: 5 days. Freezer: 2 months."),
                ("Honey Garlic Salmon", "5 min", "15 min", "2",
                 ["2 salmon fillets", "2 tbsp honey", "1 tbsp soy sauce", "2 cloves garlic, minced", "1 tbsp olive oil", "Steamed veggies for serving"],
                 ["Mix honey, soy sauce, and garlic.", "Sear salmon in olive oil, skin side down, 3 min.", "Flip, pour sauce over, cook 3-4 more minutes.", "Serve with steamed vegetables."],
                 "Fridge: 2 days. Best eaten fresh."),
                ("Breakfast Burritos", "10 min", "10 min", "4",
                 ["6 eggs, scrambled", "4 large tortillas", "1/2 cup black beans", "1/2 cup shredded cheese", "Salsa", "Salt and pepper"],
                 ["Scramble eggs with salt and pepper.", "Warm tortillas.", "Fill each with eggs, beans, cheese, and salsa.", "Roll tightly, wrap in foil for storage."],
                 "Fridge: 3 days. Freezer: 2 weeks. Reheat in microwave."),
                ("Thai Peanut Noodles", "10 min", "10 min", "4",
                 ["8 oz noodles (rice or regular)", "3 tbsp peanut butter", "2 tbsp soy sauce", "1 tbsp honey", "1 tbsp lime juice", "1 cup shredded cabbage and carrot", "Chopped peanuts for topping"],
                 ["Cook noodles per package instructions. Drain.", "Whisk peanut butter, soy sauce, honey, and lime juice.", "Toss noodles with sauce and shredded veggies.", "Top with chopped peanuts."],
                 "Fridge: 4 days. Eat cold or warm."),
            ]
        }
    ]

    for week in weeks_data:
        pdf.add_page()
        pdf.section_title(f"Week {week['num']}: {week['theme']}")
        pdf.sub_title("Weekly Grocery List")
        for line in week["grocery"].split("\n"):
            pdf.body_text(line)
        pdf.ln(3)

        for r in week["recipes"]:
            pdf.recipe_entry(r[0], r[1], r[2], r[3], r[4], r[5], r[6])

    # Meal Prep Workflow
    pdf.add_page()
    pdf.section_title("Sunday Meal Prep Workflow")
    pdf.body_text("Follow this 2-hour framework every Sunday to prep your week.")
    pdf.sub_title("Hour 1: Proteins & Grains")
    pdf.bullet("Put rice/quinoa on to cook (20 min hands-off)")
    pdf.bullet("Season and start baking chicken/salmon (20 min in oven)")
    pdf.bullet("While proteins cook: wash and chop all vegetables")
    pdf.bullet("Prep overnight oats or smoothie packs")
    pdf.sub_title("Hour 2: Assembly & Storage")
    pdf.bullet("Cook any stovetop recipes (stir-fries, scrambles)")
    pdf.bullet("Assemble bowls and containers")
    pdf.bullet("Label containers with name and date")
    pdf.bullet("Store in fridge (meals 1-3 days) and freezer (meals 4-7 days)")
    pdf.ln(3)
    pdf.sub_title("Essential Meal Prep Tools")
    pdf.bullet("Glass meal prep containers (12-pack) [AFFILIATE_LINK]")
    pdf.bullet("Good knife and cutting board")
    pdf.bullet("Sheet pans (for batch roasting)")
    pdf.bullet("Mason jars (for salads, oats, parfaits)")
    pdf.bullet("Labels or masking tape + marker")

    # Common Mistakes
    pdf.add_page()
    pdf.section_title("5 Common Meal Prep Mistakes")
    pdf.sub_title("1. Prepping Too Much at Once")
    pdf.body_text("Start with 3-4 recipes per week. Build up as you get comfortable. Overprepping leads to food waste and burnout.")
    pdf.sub_title("2. Eating the Same Thing Every Day")
    pdf.body_text("Variety prevents boredom. That's why each week has 7 different recipes. Use different sauces, spices, and toppings to keep meals interesting.")
    pdf.sub_title("3. Ignoring Storage Rules")
    pdf.body_text("Most meals last 3-4 days in the fridge. If you're prepping for 5+ days, freeze meals for later in the week.")
    pdf.sub_title("4. Skipping Seasoning")
    pdf.body_text("Bland food kills motivation. Season generously. Lemon juice, garlic, cumin, and soy sauce are your best friends.")
    pdf.sub_title("5. Not Having Backup Snacks")
    pdf.body_text("Even with meal prep, you'll get hungry between meals. Keep healthy snacks ready: nuts, fruit, yogurt, protein bars.")

    # What's Next
    pdf.add_page()
    pdf.section_title("What's Next?")
    pdf.body_text(
        "You now have 28 recipes, 4 weeks of grocery lists, and a proven prep system. "
        "Keep rotating through the weeks, swap recipes you love, and build your own collection.\n\n"
        "Ready to pair your nutrition with a training program?"
    )
    pdf.bullet("The 30-Day Glow Up -- Complete workout program for women ($12.99)")
    pdf.bullet("Home Workout Bible -- 50 exercises, 12 routines, zero equipment ($7.99)")
    pdf.bullet("Follow @novafitness on Instagram and TikTok for daily recipes and tips")
    pdf.bullet("Visit novafitness.com for free articles and resources")
    pdf.ln(5)
    pdf.body_text("Eat well. Train smart. Live bold.\n\n-- NOVA")

    pdf.final_page()

    path = os.path.join(OUTPUT_DIR, "meal-prep-mastery.pdf")
    pdf.output(path)
    print(f"Generated: {path} ({pdf.page_no()} pages)")


# =====================================================
# PRODUCT 3: HOME WORKOUT BIBLE
# =====================================================
def generate_home_workout_bible():
    pdf = NovaPDF()
    pdf.set_auto_page_break(auto=True, margin=20)

    pdf.cover_page("HOME WORKOUT\nBIBLE", "50 Exercises. 12 Routines. Zero Equipment.",
                   "Your complete bodyweight training reference\nfor home workouts")
    pdf.disclaimer_page()

    # How to use
    pdf.add_page()
    pdf.section_title("How to Use This Guide")
    pdf.body_text(
        "The Home Workout Bible is your exercise encyclopedia and routine builder. "
        "Use it in two ways:\n\n"
        "1. EXERCISE LIBRARY (Pages 4-18): Look up any exercise for detailed form cues, "
        "muscle targets, and modifications.\n\n"
        "2. READY-MADE ROUTINES (Pages 19-26): Pick a routine that matches your goal "
        "for the day and follow it step by step.\n\n"
        "3. MONTHLY CALENDAR (Pages 27-29): Follow the 4-week plan for structured, "
        "progressive training.\n\n"
        "Every exercise includes a beginner modification so you can start at any level."
    )

    # Exercise Library
    exercises = {
        "Lower Body": [
            ("Bodyweight Squat", "Quads, Glutes, Hamstrings", "Beginner", "Stand with feet shoulder-width apart. Lower your hips back and down as if sitting in a chair. Keep chest up and knees tracking over toes. Drive through heels to stand.", "3 x 12", "Half squat -- only go halfway down", "Push knees slightly outward to activate glutes"),
            ("Sumo Squat", "Inner Thighs, Glutes, Quads", "Beginner", "Wide stance with toes pointed out at 45 degrees. Lower straight down, keeping torso upright. Squeeze inner thighs and glutes to stand.", "3 x 12", "Shorter range of motion", "Keep weight in your heels"),
            ("Jump Squat", "Quads, Glutes, Calves", "Intermediate", "Perform a regular squat, then explode upward into a jump. Land softly with bent knees and immediately lower into the next rep.", "3 x 10", "Squat with calf raise instead of jumping", "Land as quietly as possible"),
            ("Forward Lunge", "Quads, Glutes, Hamstrings", "Beginner", "Step forward with one foot, lowering until both knees are at 90 degrees. Push through the front heel to return to standing.", "3 x 10 each", "Shorter step, less depth", "Keep front knee behind toes"),
            ("Reverse Lunge", "Quads, Glutes, Hamstrings", "Beginner", "Step backward, lowering the back knee toward the floor. Front thigh should be parallel to the ground. Push through front foot to return.", "3 x 10 each", "Hold onto a chair for balance", "Keep torso perfectly upright"),
            ("Walking Lunge", "Quads, Glutes, Core", "Intermediate", "Step forward into a lunge, then bring the back foot forward into the next lunge. Continue walking forward.", "3 x 10 each", "Stationary lunges instead", "Take long strides for more glute activation"),
            ("Curtsy Lunge", "Glutes, Inner Thighs, Quads", "Intermediate", "Step one foot behind and across your body, lowering into a curtsy position. Both knees bend to 90 degrees.", "3 x 10 each", "Smaller cross-behind step", "Keep hips square facing forward"),
            ("Glute Bridge", "Glutes, Hamstrings, Core", "Beginner", "Lie on your back with knees bent, feet flat. Drive through heels to lift hips until body forms a straight line from shoulders to knees. Squeeze glutes at the top.", "3 x 15", "Smaller range of motion", "Hold for 2 seconds at the top"),
            ("Single-Leg Glute Bridge", "Glutes, Hamstrings, Core", "Intermediate", "Same as glute bridge but extend one leg straight. Drive through the planted foot to lift hips.", "3 x 10 each", "Regular glute bridge", "Keep hips level -- don't tilt"),
            ("Donkey Kicks", "Glutes", "Beginner", "On all fours, kick one leg back and up, keeping knee bent at 90 degrees. Squeeze glute at the top. Return without touching the floor.", "3 x 12 each", "Smaller range of motion", "Don't arch your lower back"),
            ("Fire Hydrants", "Glute Medius, Hip Abductors", "Beginner", "On all fours, lift one knee out to the side while keeping it bent. Lift to hip height, pause, return.", "3 x 12 each", "Smaller lift", "Keep core engaged, don't shift weight"),
            ("Wall Sit", "Quads, Glutes", "Beginner", "Lean against a wall with thighs parallel to the floor, knees at 90 degrees. Hold the position.", "3 x 30 sec", "Higher position (less bend)", "Press back firmly into the wall"),
            ("Calf Raises", "Calves", "Beginner", "Stand on the edge of a step or flat ground. Rise onto your toes as high as possible, then lower slowly.", "3 x 15", "Flat ground, both feet", "Pause at the top for 1 second"),
            ("Step-Ups", "Quads, Glutes, Calves", "Intermediate", "Step onto a sturdy chair or bench with one foot. Drive through that foot to stand fully on top. Step back down.", "3 x 10 each", "Lower step height", "Don't push off the back foot"),
            ("Bulgarian Split Squat", "Quads, Glutes, Balance", "Advanced", "Place rear foot on a chair behind you. Lower your body until front thigh is parallel to the floor. Drive through front heel to stand.", "3 x 8 each", "Regular split squat (rear foot on floor)", "Keep torso upright, control the descent"),
        ],
        "Upper Body": [
            ("Standard Push-Up", "Chest, Shoulders, Triceps, Core", "Intermediate", "Hands slightly wider than shoulders, body in a straight line. Lower chest to the floor, push back up.", "3 x 10", "Push-up from knees", "Elbows at 45 degrees, not flared"),
            ("Modified Push-Up (Knees)", "Chest, Shoulders, Triceps", "Beginner", "Same as standard push-up but with knees on the ground. Keep a straight line from head to knees.", "3 x 10", "Wall push-ups for even less resistance", "Still lower chest all the way to the floor"),
            ("Diamond Push-Up", "Triceps, Chest", "Advanced", "Hands together under chest forming a diamond shape. Lower chest to hands, push up. Elbows stay close to body.", "3 x 8", "Standard push-up", "Keep elbows pointing backward"),
            ("Wide Push-Up", "Chest (outer), Shoulders", "Intermediate", "Hands placed wider than shoulder width. Lower chest to floor. Greater chest activation than standard.", "3 x 10", "Wide push-up from knees", "Don't let elbows go past 90 degrees"),
            ("Pike Push-Up", "Shoulders, Triceps", "Advanced", "Start in downward dog position with hips high. Bend elbows to lower head toward floor. Push back up.", "3 x 8", "Shorten the pike angle", "Head goes forward, not straight down"),
            ("Tricep Dips (Chair)", "Triceps, Shoulders", "Beginner", "Hands on chair edge behind you, fingers forward. Lower body by bending elbows to 90 degrees. Push back up.", "3 x 10", "Keep feet closer to chair, bend knees more", "Don't shrug shoulders"),
            ("Plank Shoulder Taps", "Core, Shoulders, Chest", "Intermediate", "In push-up position, tap each shoulder with opposite hand while keeping hips stable.", "3 x 10 each", "Wider foot stance for balance", "Move slowly to prevent hip rotation"),
            ("Inchworms", "Core, Shoulders, Hamstrings", "Beginner", "Stand, bend forward, walk hands out to plank position. Hold 1 second. Walk hands back, stand up.", "3 x 8", "Bend knees when reaching down", "Keep legs as straight as possible"),
            ("Arm Circles", "Shoulders, Upper Back", "Beginner", "Extend arms to the sides. Make small circles, gradually increasing size. Reverse direction.", "3 x 15 each dir", "Smaller circles", "Keep arms at shoulder height"),
            ("Superman", "Lower Back, Glutes, Shoulders", "Beginner", "Lie face down, extend arms overhead. Lift arms, chest, and legs off the floor simultaneously. Hold.", "3 x 10 (3s hold)", "Lift just arms or just legs", "Squeeze glutes and back muscles"),
        ],
        "Core": [
            ("Forearm Plank", "Core, Shoulders", "Beginner", "Forearms on floor, body in a straight line. Hold the position. Engage abs, glutes, and quads.", "3 x 30 sec", "Plank from knees", "Don't let hips sag or pike up"),
            ("Side Plank", "Obliques, Core", "Intermediate", "Lie on one side, stack feet, lift hips on forearm. Body forms a straight diagonal line.", "3 x 20 sec each", "Bottom knee on the floor", "Stack hips vertically"),
            ("Dead Bug", "Deep Core, Hip Flexors", "Beginner", "Lie on back, arms up, knees at 90 degrees. Extend opposite arm and leg, keeping lower back pressed down.", "3 x 10 each", "Only move legs, keep arms still", "Exhale as you extend"),
            ("Bicycle Crunches", "Obliques, Rectus Abdominis", "Intermediate", "Lie on back, hands behind head. Bring knee to opposite elbow in a cycling motion.", "3 x 12 each", "Slower movement, feet on floor", "Don't pull on your neck"),
            ("Mountain Climbers", "Core, Hip Flexors, Cardio", "Intermediate", "In push-up position, rapidly drive knees toward chest in a running motion.", "3 x 12 each", "Slow mountain climbers", "Keep hips level with shoulders"),
            ("Leg Raises", "Lower Abs, Hip Flexors", "Intermediate", "Lie flat, legs straight. Raise legs to 90 degrees, lower slowly without touching floor.", "3 x 10", "Bend knees slightly", "Press lower back into the floor"),
            ("Flutter Kicks", "Lower Abs, Hip Flexors", "Beginner", "Lie flat, hands under hips. Alternate kicking legs up and down in a small range.", "3 x 20 each", "Raise legs higher", "Keep lower back pressed down"),
            ("Russian Twists", "Obliques, Core", "Intermediate", "Sit with knees bent, lean back 45 degrees. Rotate torso side to side, touching floor beside hips.", "3 x 12 each", "Keep feet on the floor", "Rotate from your torso, not just arms"),
            ("Bird Dogs", "Core, Lower Back, Balance", "Beginner", "On all fours, extend opposite arm and leg simultaneously. Hold, return. Alternate.", "3 x 10 each", "Only extend one limb at a time", "Keep hips and shoulders level"),
            ("Toe Touches", "Upper Abs", "Beginner", "Lie on back, legs straight up at 90 degrees. Reach hands toward toes, lifting shoulder blades off floor.", "3 x 12", "Bend knees slightly", "Don't use momentum"),
            ("Plank Jacks", "Core, Cardio", "Intermediate", "In plank position, jump feet apart and back together like a jumping jack.", "3 x 12", "Step feet out one at a time", "Keep hips stable"),
            ("V-Ups", "Core, Hip Flexors", "Advanced", "Lie flat, simultaneously raise legs and torso to form a V shape. Reach hands toward toes.", "3 x 8", "Tuck knees instead of straight legs", "Control the descent"),
            ("Reverse Crunches", "Lower Abs", "Intermediate", "Lie on back, knees bent. Curl hips off the floor toward chest. Lower slowly.", "3 x 12", "Smaller range of motion", "Don't swing your legs"),
            ("Hollow Body Hold", "Deep Core", "Advanced", "Lie on back, extend arms overhead and legs out. Lift everything 6 inches off the floor. Hold.", "3 x 15 sec", "Bend knees, arms by sides", "Press lower back into floor"),
            ("Bear Crawl", "Core, Shoulders, Quads", "Intermediate", "On all fours, lift knees 1 inch off floor. Crawl forward moving opposite hand and foot together.", "3 x 10 steps", "Hold bear crawl position without moving", "Keep knees hovering just above the floor"),
        ],
        "Cardio": [
            ("Jumping Jacks", "Full Body, Cardio", "Beginner", "Jump feet apart while raising arms overhead. Jump back together. Maintain rhythm.", "3 x 20", "Step out to the side instead of jumping", "Land softly on the balls of your feet"),
            ("High Knees", "Hip Flexors, Core, Cardio", "Intermediate", "Run in place driving knees up to hip height. Pump arms for momentum.", "3 x 20 each", "March in place with high knees", "Stay on the balls of your feet"),
            ("Burpees", "Full Body, Cardio", "Advanced", "Squat down, kick feet back to plank, do a push-up, jump feet forward, jump up with arms overhead.", "3 x 8", "Step back to plank, skip push-up and jump", "Keep core tight throughout"),
            ("Skaters", "Glutes, Quads, Cardio", "Intermediate", "Leap laterally from one foot to the other, swinging arms for balance. Land softly on each side.", "3 x 12 each", "Smaller lateral steps", "Land with a soft bent knee"),
            ("Squat Jumps", "Quads, Glutes, Calves, Cardio", "Intermediate", "Perform a squat, then jump explosively. Land softly and immediately squat again.", "3 x 10", "Squat with calf raise", "Absorb the landing through your legs"),
            ("Tuck Jumps", "Quads, Core, Cardio", "Advanced", "Jump straight up, pulling knees toward chest at the top. Land softly with bent knees.", "3 x 8", "Regular jump squats", "Drive knees up, don't bend forward"),
            ("Butt Kicks", "Hamstrings, Cardio", "Beginner", "Jog in place, kicking heels up toward your glutes with each step.", "3 x 20 each", "Walk in place with heel kicks", "Keep your core upright"),
            ("Lateral Shuffles", "Quads, Glutes, Agility", "Beginner", "In an athletic stance, shuffle sideways quickly for 5-6 steps, then reverse direction.", "3 x 10 each dir", "Slower, wider steps", "Stay low in an athletic crouch"),
            ("Star Jumps", "Full Body, Cardio", "Intermediate", "From a squat position, jump up and spread arms and legs into a star shape. Land in squat.", "3 x 8", "Half star -- just jump with arms up", "Full extension at the top"),
            ("Speed Skips", "Calves, Quads, Cardio", "Beginner", "Skip in place with exaggerated arm swings and knee drives. Build speed gradually.", "3 x 20 each", "Regular skipping", "Drive opposite arm with each knee"),
        ]
    }

    for category, exs in exercises.items():
        pdf.add_page()
        pdf.section_title(f"Exercise Library: {category}")
        for name, muscles, diff, desc, sets, mod, tip in exs:
            if pdf.get_y() > 230:
                pdf.add_page()
            pdf.set_font("Helvetica", "B", 11)
            pdf.set_text_color(*pdf.BLACK)
            pdf.cell(0, 7, name, new_x="LMARGIN", new_y="NEXT")
            pdf.set_font("Helvetica", "", 9)
            pdf.set_text_color(*pdf.ROSE_GOLD)
            pdf.cell(0, 5, f"Muscles: {muscles} | Difficulty: {diff} | {sets}", new_x="LMARGIN", new_y="NEXT")
            pdf.set_font("Helvetica", "", 9)
            pdf.set_text_color(60, 60, 60)
            pdf.multi_cell(0, 5, desc)
            pdf.set_font("Helvetica", "I", 8)
            pdf.set_text_color(120, 120, 120)
            pdf.cell(0, 5, f"Beginner mod: {mod} | Pro tip: {tip}", new_x="LMARGIN", new_y="NEXT")
            pdf.ln(4)

    # 12 Routines
    routines = [
        ("Glute Burner", "Lower Body Focus", "30 min", "Intermediate",
         ["Arm Circles (15 each direction)", "Bodyweight Squats (10)", "Leg Swings (10 each)", "Hip Circles (10 each)"],
         [("Glute Bridges", "4 x 15", "30s"), ("Sumo Squats", "3 x 12", "35s"), ("Donkey Kicks", "3 x 15 each", "30s"), ("Fire Hydrants", "3 x 12 each", "30s"), ("Curtsy Lunges", "3 x 10 each", "35s"), ("Wall Sit", "3 x 30s", "30s"), ("Single-Leg Glute Bridge", "3 x 10 each", "35s")],
         ["Quad Stretch (30s each)", "Hip Flexor Stretch (30s each)", "Pigeon Pose (30s each)", "Child's Pose (60s)"]),
        ("Core Crusher", "Abs & Obliques", "25 min", "Intermediate",
         ["Inchworms (5)", "Hip Circles (10 each)", "Cat-Cow (10)", "Dead Bugs (6 each, slow)"],
         [("Forearm Plank", "3 x 30s", "30s"), ("Bicycle Crunches", "3 x 15 each", "30s"), ("Leg Raises", "3 x 10", "30s"), ("Russian Twists", "3 x 12 each", "30s"), ("Side Plank", "3 x 20s each", "30s"), ("Reverse Crunches", "3 x 12", "30s")],
         ["Cobra Stretch (30s)", "Seated Twist (30s each)", "Child's Pose (60s)"]),
        ("Full Body Blast", "Total Body", "30 min", "Intermediate",
         ["Jumping Jacks (20)", "Arm Circles (10 each)", "Bodyweight Squats (10)", "Inchworms (5)"],
         [("Squats", "3 x 12", "35s"), ("Push-Ups", "3 x 10", "35s"), ("Reverse Lunges", "3 x 10 each", "35s"), ("Plank Shoulder Taps", "3 x 10 each", "30s"), ("Glute Bridges", "3 x 15", "30s"), ("Mountain Climbers", "3 x 12 each", "30s"), ("Superman", "3 x 10", "30s")],
         ["Quad Stretch (30s each)", "Chest Stretch (30s)", "Hamstring Stretch (30s each)", "Child's Pose (60s)"]),
        ("Cardio Inferno", "HIIT", "25 min", "Advanced",
         ["March in Place (30s)", "Arm Circles (15 each)", "Leg Swings (10 each)", "Bodyweight Squats (10)"],
         [("Burpees", "3 x 10", "45s"), ("High Knees", "3 x 20 each", "30s"), ("Jump Squats", "3 x 12", "35s"), ("Skaters", "3 x 12 each", "30s"), ("Mountain Climbers", "3 x 15 each", "30s"), ("Star Jumps", "3 x 10", "35s")],
         ["Walking in Place (60s)", "Quad Stretch (30s each)", "Hamstring Stretch (30s each)", "Deep Breathing (60s)"]),
        ("Upper Body Sculpt", "Arms, Shoulders, Back", "25 min", "Intermediate",
         ["Arm Circles (15 each)", "Inchworms (5)", "Plank Hold (15s)", "Shoulder Rolls (10 each)"],
         [("Push-Ups", "4 x 10", "35s"), ("Tricep Dips", "3 x 12", "35s"), ("Diamond Push-Ups", "3 x 6", "40s"), ("Pike Push-Ups", "3 x 6", "40s"), ("Plank Shoulder Taps", "3 x 12 each", "30s"), ("Superman", "3 x 12", "30s")],
         ["Chest Stretch (30s)", "Tricep Stretch (30s each)", "Shoulder Stretch (30s each)", "Child's Pose (60s)"]),
        ("Lower Body + Cardio Combo", "Legs & Heart Rate", "30 min", "Intermediate",
         ["High Knees March (30s)", "Hip Circles (10 each)", "Bodyweight Squats (10)", "Leg Swings (10 each)"],
         [("Jump Squats", "3 x 10", "35s"), ("Walking Lunges", "3 x 10 each", "35s"), ("Glute Bridges", "3 x 15", "30s"), ("Skaters", "3 x 12 each", "30s"), ("Step-Ups", "3 x 10 each", "35s"), ("High Knees", "3 x 20 each", "30s"), ("Wall Sit", "3 x 30s", "30s")],
         ["Quad Stretch (30s each)", "Calf Stretch (30s each)", "Hip Flexor Stretch (30s each)", "Deep Breathing (60s)"]),
        ("Core + Cardio Mix", "Abs & Conditioning", "25 min", "Intermediate",
         ["Jumping Jacks (20)", "Cat-Cow (10)", "Dead Bugs (6 each)", "Mountain Climbers slow (8 each)"],
         [("Plank Jacks", "3 x 12", "30s"), ("Bicycle Crunches", "3 x 15 each", "30s"), ("Burpees", "3 x 8", "40s"), ("Flutter Kicks", "3 x 20 each", "30s"), ("Toe Touches", "3 x 12", "30s"), ("High Knees", "3 x 20 each", "30s")],
         ["Cobra Stretch (30s)", "Seated Twist (30s each)", "Child's Pose (60s)"]),
        ("Booty & Legs", "Glutes + Hamstrings", "30 min", "Beginner",
         ["Bodyweight Squats (10)", "Leg Swings (10 each)", "Hip Circles (10 each)", "Glute Bridge (5, slow)"],
         [("Sumo Squats", "3 x 15", "35s"), ("Glute Bridges", "4 x 12", "30s"), ("Donkey Kicks", "3 x 15 each", "30s"), ("Reverse Lunges", "3 x 10 each", "35s"), ("Fire Hydrants", "3 x 12 each", "30s"), ("Calf Raises", "3 x 15", "25s"), ("Wall Sit", "3 x 25s", "30s")],
         ["Quad Stretch (30s each)", "Hamstring Stretch (30s each)", "Pigeon Pose (30s each)", "Butterfly Stretch (30s)"]),
        ("Total Body AMRAP", "As Many Rounds As Possible", "30 min", "Advanced",
         ["Jumping Jacks (20)", "Inchworms (5)", "Bodyweight Squats (10)", "Arm Circles (15 each)"],
         [("Complete as many rounds as possible in 20 min:", "", ""), ("Squats x 10", "", ""), ("Push-Ups x 8", "", ""), ("Lunges x 8 each leg", "", ""), ("Mountain Climbers x 10 each", "", ""), ("Plank Hold x 20s", "", "")],
         ["Walk in Place (60s)", "Full Body Stretch Sequence (4 min)"]),
        ("Active Recovery Flow", "Low Intensity", "25 min", "Beginner",
         ["Deep Breathing (60s)", "Neck Rolls (10 each)", "Shoulder Rolls (10 each)", "Standing Side Stretch (15s each)"],
         [("Cat-Cow", "10 reps, slow", "None"), ("Bird Dogs", "3 x 8 each, slow", "20s"), ("Dead Bugs", "3 x 6 each, slow", "20s"), ("Glute Bridges", "3 x 10, hold 3s", "20s"), ("Inchworms", "5, hold plank 5s", "20s"), ("Child's Pose", "Hold 60s", "None")],
         ["Full body static stretch sequence (5 min)", "Deep breathing, eyes closed (60s)"]),
        ("Tabata Challenge", "20s On / 10s Off", "25 min", "Advanced",
         ["Jumping Jacks (30s)", "Bodyweight Squats (30s)", "Arm Circles (30s)", "High Knees March (30s)"],
         [("8 rounds of 20s work / 10s rest for each:", "", ""), ("Round 1-2: Squat Jumps", "20s on / 10s off", ""), ("Round 3-4: Push-Ups", "20s on / 10s off", ""), ("Round 5-6: Mountain Climbers", "20s on / 10s off", ""), ("Round 7-8: Burpees", "20s on / 10s off", ""), ("Rest 1 min between exercise pairs", "", "")],
         ["Walking in Place (60s)", "Quad Stretch (30s each)", "Chest Stretch (30s)", "Deep Breathing (60s)"]),
        ("The NOVA 30", "Full Body, 30 Minutes", "30 min", "Intermediate",
         ["Jumping Jacks (20)", "Inchworms (5)", "Leg Swings (10 each)", "Hip Circles (10 each)"],
         [("Squats", "3 x 12", "30s"), ("Push-Ups", "3 x 10", "30s"), ("Glute Bridges", "3 x 15", "30s"), ("Plank", "3 x 30s", "30s"), ("Reverse Lunges", "3 x 10 each", "30s"), ("Bicycle Crunches", "3 x 12 each", "30s"), ("Jumping Jacks", "3 x 20", "30s")],
         ["Quad Stretch (30s each)", "Hamstring Stretch (30s each)", "Chest Stretch (30s)", "Child's Pose (60s)"]),
    ]

    pdf.add_page()
    pdf.section_title("12 Complete Routines")
    pdf.body_text("Each routine includes warm-up, main workout, and cool-down. Pick the one that matches your goal for the day.")

    for name, focus, duration, diff, warmup, workout, cooldown in routines:
        pdf.add_page()
        pdf.sub_title(f"{name}")
        pdf.set_font("Helvetica", "", 9)
        pdf.set_text_color(*pdf.ROSE_GOLD)
        pdf.cell(0, 6, f"Focus: {focus} | Duration: {duration} | Level: {diff}", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(3)
        pdf.small_heading("Warm-Up (5 min)")
        for w in warmup:
            pdf.bullet(w)
        pdf.ln(2)
        pdf.small_heading("Main Workout")
        for ex_name, sets, rest in workout:
            if sets:
                pdf.exercise_entry(ex_name, sets, rest, "")
            else:
                pdf.set_font("Helvetica", "B", 10)
                pdf.set_text_color(*pdf.BLACK)
                pdf.cell(0, 7, ex_name, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(2)
        pdf.small_heading("Cool-Down (5 min)")
        for c in cooldown:
            pdf.bullet(c)

    # Monthly Calendar
    pdf.add_page()
    pdf.section_title("Monthly Training Calendar")
    pdf.body_text("Follow this 4-week rotation for structured, progressive training. Rest when indicated.")

    cal_data = [
        ("Week 1 -- Foundation", [
            "Mon: Routine 3 (Full Body Blast)",
            "Tue: Routine 2 (Core Crusher)",
            "Wed: REST or Routine 10 (Active Recovery)",
            "Thu: Routine 8 (Booty & Legs)",
            "Fri: Routine 5 (Upper Body Sculpt)",
            "Sat: Routine 10 (Active Recovery)",
            "Sun: REST"
        ]),
        ("Week 2 -- Build", [
            "Mon: Routine 12 (The NOVA 30)",
            "Tue: Routine 1 (Glute Burner)",
            "Wed: REST or Routine 10 (Active Recovery)",
            "Thu: Routine 7 (Core + Cardio Mix)",
            "Fri: Routine 6 (Lower Body + Cardio Combo)",
            "Sat: Routine 10 (Active Recovery)",
            "Sun: REST"
        ]),
        ("Week 3 -- Push", [
            "Mon: Routine 4 (Cardio Inferno)",
            "Tue: Routine 5 (Upper Body Sculpt)",
            "Wed: REST or Routine 10 (Active Recovery)",
            "Thu: Routine 1 (Glute Burner)",
            "Fri: Routine 9 (Total Body AMRAP)",
            "Sat: Routine 10 (Active Recovery)",
            "Sun: REST"
        ]),
        ("Week 4 -- Peak", [
            "Mon: Routine 11 (Tabata Challenge)",
            "Tue: Routine 8 (Booty & Legs)",
            "Wed: REST",
            "Thu: Routine 3 (Full Body Blast)",
            "Fri: Routine 4 (Cardio Inferno)",
            "Sat: Routine 12 (The NOVA 30)",
            "Sun: REST"
        ])
    ]

    for week_name, days in cal_data:
        pdf.sub_title(week_name)
        for day in days:
            pdf.bullet(day)
        pdf.ln(3)

    # What's Next
    pdf.add_page()
    pdf.section_title("Keep Going")
    pdf.body_text(
        "You now have a complete exercise library and training system at your fingertips. "
        "Rotate through the calendar, try new routines, and keep challenging yourself.\n\n"
        "Ready for more structure?"
    )
    pdf.bullet("The 30-Day Glow Up -- A progressive 4-week transformation program ($12.99)")
    pdf.bullet("Meal Prep Mastery -- Fuel your workouts with 28 easy recipes ($9.99)")
    pdf.bullet("Follow @novafitness on Instagram and TikTok")
    pdf.bullet("Visit novafitness.com for free articles and resources")
    pdf.ln(5)
    pdf.body_text("Train smart. Live bold.\n\n-- NOVA")

    pdf.final_page()

    path = os.path.join(OUTPUT_DIR, "home-workout-bible.pdf")
    pdf.output(path)
    print(f"Generated: {path} ({pdf.page_no()} pages)")


# --- Run All ---
if __name__ == "__main__":
    print("Generating NOVA Fitness PDF products...\n")
    generate_30day_glow_up()
    generate_meal_prep()
    generate_home_workout_bible()
    print("\nAll products generated successfully!")
