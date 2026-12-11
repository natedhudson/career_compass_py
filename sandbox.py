# Career Compass
# Create by: Nate Hudson 10/2026

import random

def get_valid_input(valid_options, error_message):
    answer = input("> ").strip()

    while answer not in valid_options:
            print(error_message)
            answer = input("> ").strip()
    
    return answer


def ask_menu(question, options):
    print(question)
    print()

    for number, option in enumerate(options, 1):
        print(f"{number}. {option}")

    print()

    valid = [str(n) for n in range(1, len(options) + 1)]

    answer = get_valid_input(
        valid,
        f"Please enter a valid option (1-{len(options)})."
    )

    print()

    return options[int(answer) - 1]
 
user_profile = {
    "Income": 0,
    "Work_life_balance": 0,
    "Purpose": 0,
    "Job_security": 0,
    "Growth": 0,
    "Well_being": 0,
}

user_needs = {}


print("Welcome to Career Compass!")
print()
print("I'm here to help you explore opportunities, overcome obstacles, and better understand your next steps.")
print()
print("Which path would you like to explore?")
print()

options = [

    "1. Explore careers that might be a good fit for me",
    "2. Take my career to the next level",
    "3. Find a job",
    "4. Improve my resume",
    "5. Prepare for interviews",
    "6. Continue my education",
    "7. I'm not sure yet"

]

for option in options:
    
    print(option)

print()

choice = get_valid_input(
    ["1", "2", "3", "4", "5", "6", "7"],
    "Please enter a valid option (1-7)."
)

print()

if choice == "1":
    print("You're in the right place!")
    print()
    print("People explore new careers for all kinds of reasons.")
    print()
    print("What made you decide that now might be the right time for a change?")
    print()
    print("1. I know I'm capable of more and want to earn more")
    print("2. Work is taking too much from the rest of my life")
    print("3. I'm no longer excited about the work I do")
    print("4. I'm concerned about my future in my current field")
    print("5. I've outgrown my current role and am ready for a new challenge")
    print("6. My work is leaving me stressed, exhausted and/or burned out")
    print()

    answer = get_valid_input(
        ["1", "2", "3", "4", "5", "6"],
        "Please enter a valid option (1-6)."
)

    print()

    if answer == "1":
        user_profile["Income"] += 5

        print("""

I like that mindset.

Recognizing your potential is often the first step toward something bigger.

Let's see what's standing between you and the opportunities you're looking for.


1. I don't know what careers pay more
2. I don't have the right skills
3. I don't know what opportunities are available
4. I feel stuck in my current path
5. I don't know where to start
6. I haven't figured that out yet

""")

        need = get_valid_input(
        ["1", "2", "3", "4", "5", "6"],
        "Please enter a valid option (1-6)."
)

        print()

        if need == "1":
            user_needs["Income"] = "career_information"

            print("""

That's completely understandable.

A lot of people reach this point. They know they're capable of more, but they're not sure which direction will take them there.

Let's start exploring some possibilities.

""")
        
        elif need == "2":
            user_needs["Income"] = "skills_gap"

            print("""

That can feel frustrating.

Knowing where you want to go is one thing. Feeling confident you have the skills to get there is another.
    
The good news is that skills can be built, and there are often more paths forward than people realize.

Let's take a look at what those paths might be.

    """)

        elif need == "3":
            user_needs["Income"] = "opportunity_awareness"

            print("""

That's completely understandable.
                    
There are often more opportunities out there than people realize.

Sometimes the hardest part isn't finding a new direction. It's knowing where to start looking.

Let's see if we can uncover some possibilities together.

    """)

        elif need == "4":
            user_needs["Income"] = "career_stagnation"

            print("""
        
Feeling stuck can be frustrating.
    
But being stuck doesn't mean you've reached the end of the road.

The skills and experiences you've built along the way may open more doors than you think.

Let's explore where those doors might lead.

    """)

        elif need == "5":
            user_needs["Income"] = "starting_point"

            print("""
        
That's completely understandable.
    
When you're standing at the beginning of a new path, it isn't always clear which direction to take first.

The good news is that every journey starts with a single step.

Let's figure out what that first step might look like for you.

""")

        elif need == "6":
            user_needs["Income"] = "unclear"

            print("""
        
That's completely okay.

You don't need to have everything figured out before you start exploring new opportunities.

Sometimes asking the right questions is what helps the answers become clear.

Let's explore it together and see what stands out to you.""")
        
    elif answer == "2":
        user_profile["Work_life_balance"] += 5

        print("That makes a lot of sense.")
        print()
        print("Life is about more than work, and finding the right balance can make a huge difference.")
        print()
        print("Let's see what's having the biggest impact on you right now.")
        print("""
    
1. I don't have enough time for family and friends
2. I rarely have time to rest and recharge
3. Work-related stress follows me home
4. My schedule doesn't give me enough flexibility
5. My work no longer fits the life I want
6. I'm not sure

""")
        
    
        need = get_valid_input(
            ["1", "2", "3", "4", "5", "6"],
            "Please enter a valid option (1-6)."
        )

        print()

        if need == "1":
            user_needs["Work_life_balance"] = "family_time"

            print("""

That can be difficult.

The people we care about are often the reason we work so hard in the first place.

When work begins taking too much time away from them, it's natural to start looking for a better balance.

Let's explore what a healthier balance might look like for you.
        
        """)
    
        elif need == "2":
            user_needs["Work_life_balance"] = "recovery_time"

            print("""
        
That can wear on you over time.

Everyone needs time to rest and recharge, but work doesn't always leave room for it.

When that happens, it's natural to start wondering if there's a different way forward.

Let's explore what a healthier pace might look like for you.
        
        """)
    
        elif need == "3":
            user_needs["Work_life_balance"] = "less_stress"

            print("""

That can be difficult to carry day after day.

When stress follows us home, it can start affecting far more than just our work lives.

It's completely understandable to want a healthier balance when work begins taking that kind of toll.

Let's explore what a less stressful path might look like for you.

""")
    
        elif need == "4":
            user_needs["Work_life_balance"] = "schedule_flexibility"

            print("""

That can be frustrating.

We all have responsibilities, priorities, and commitments outside of work.

When your schedule no longer leaves room for them, it's natural to start wanting something more flexible.

Let's explore what a better fit might look like for you.

""")

        elif need == "5":
            user_needs["Work_life_balance"] = "work_life_alignment"

            print("""
        
That makes a lot of sense.

Our careers don't exist separately from the rest of our lives.

When work no longer fits the life you want, it's natural to start looking for a better balance.

Let's explore what that balance might look like for you.

""")
    
        elif need == "6":
            user_needs["Work_life_balance"] = "unclear"

            print("""
        
That's completely okay.

You don't need to have everything figured out before you start exploring ways to improve your balance.

Sometimes asking the right questions is what helps the answers become clear.

Let's see what we can discover together.

""")

    elif answer == "3":
        user_profile["Purpose"] += 5

        print("That can be a difficult feeling to ignore.")
        print()
        print("When work stops feeling meaningful, it's natural to start wondering if something better is out there.")
        print()
        print("Let's take a look at what's missing for you right now.")
        print("""
    
1. I don't feel like I'm helping people in a meaningful way
2. I don't feel like my work makes a positive difference
3. My work isn't connected to something I believe in 
4. I don't feel like I'm using my strengths and talents enough
5. I feel disconnected from the work I do
6. I'm not sure
    
    """)

        need = get_valid_input(
            ["1", "2", "3", "4", "5", "6"],
            "Please enter a valid option (1-6)."
        )
    
        print()

        if need == "1":
            user_needs["Purpose"] = "direct_impact"

            print("""
        
That makes a lot of sense.

For many people, meaningful work isn't just about what they do. It's about knowing their efforts are helping someone in a meaningful way.

When that feeling is missing, it's natural to start looking for something more.

Let's explore what that might look like for you.

""")

        elif need == "2":
            user_needs["Purpose"] = "positive_difference"

            print("""
That can be difficult.

Knowing that your work is making a positive difference can give even challenging days a greater sense of purpose.

When that feeling is missing, it's natural to start looking for something that feels more impactful.

Let's explore what that might look like for you.

""")

        elif need == "3":
            user_needs["Purpose"] = "values_alignment"

            print("""

That makes a lot of sense.

Work often feels more meaningful when it reflects the values and beliefs that matter most to us.

When that connection is missing, it's natural to start looking for something that feels more aligned.

Let's explore what that alignment might look like for you.

""")

        elif need == "4":
            user_needs["Purpose"] = "strength_utilization"

            print("""
        
That makes a lot of sense.

Few things are more frustrating than knowing you're capable of more but not having the opportunity to use your strengths fully.

When that happens, it's natural to start looking for work that feels more challenging and rewarding.

Let's explore what that might look like for you.

""")

        elif need == "5":
            user_needs["Purpose"] = "work_connection"

            print("""

That makes a lot of sense.

It's difficult to stay engaged in work that no longer feels connected to who you are or what matters to you.

When that connection starts to fade, it's natural to begin looking for something more meaningful.

Let's explore what that connection might look like for you.

""")

        elif need == "6":
            user_needs["Purpose"] = "unclear"

            print("""
        
That's completely okay.

Sometimes it's easier to recognize that something feels missing than it is to explain exactly what it is.

Part of this journey is figuring that out, and you're already taking that first step.

Let's keep exploring and see what resonates with you.

""")

    elif answer == "4":
        user_profile["Job_security"] += 5

        print("That's completely understandable.")
        print()
        print("It's hard to focus on what's next when you're uncertain about the future.")
        print()
        print("Let's take a look at what's causing the most uncertainty right now.")
        print("""
    
1. I'm not sure my field has a strong future
2. I don't have a clear picture of where my career is headed
3. I worry my skills may become outdated or less marketable
4. I'm worried about my long-term financial stability
5. I worry about layoffs or unexpected job changes
6. I'm not sure

""")

        need = get_valid_input(
            ["1", "2", "3", "4", "5", "6"],
            "Please enter a valid option (1-6)."
        )
        
        print()

        if need == "1":
            user_needs["Job_security"] = "future_viability"

            print("""
            
That can be a difficult uncertainty to carry.

It's hard to feel confident about your future when you're not sure what the future of your field looks like.

You shouldn't have to feel like you're building your future on uncertain ground.

Let's take a look at what might help you feel more secure moving forward.

""")
                        
        elif need == "2":
            user_needs["Job_security"] = "career_direction"

            print("""

That makes a lot of sense.

It's hard to feel confident about the future when you're not sure where your current path is leading.

A clear sense of direction can make even difficult decisions feel more manageable.

Let's explore what that direction might look like for you.

""")
              
        elif need == "3":
            user_needs["Job_security"] = "marketable_skills"

            print("""

That can be an unsettling feeling.

When things are changing around us, it's natural to wonder whether we're keeping up.

The good news is that skills can evolve, and many of the strengths you've already developed may be more valuable than you realize.

Let's take a look at what might help you feel more confident about what's ahead.

""")

        elif need == "4":
            user_needs["Job_security"] = "financial_stability"

            print("""

That can be stressful.

When financial concerns are weighing on your mind, it's not always easy to focus on what's next.

It's understandable to want a future that feels more secure and predictable.

Let's explore what might help create that sense of stability.

""")

        elif need == "5":
            user_needs["Job_security"] = "employment_stability"

            print("""

That can be a difficult uncertainty to carry.

When you're worried about layoffs or unexpected changes, it can be hard to feel fully confident about the future.

It's completely understandable to want a stronger sense of stability and control.

Let's see what might help you feel more secure moving forward.

""")

        elif need == "6":
            user_needs["Job_security"] = "unclear"

            print("""

That's completely okay.

Sometimes we know something feels uncertain long before we understand exactly why.

Part of this process is turning that uncertainty into clarity, one step at a time.

Let's keep exploring and see what we discover together.

""")

    elif answer == "5":
        user_profile["Growth"] += 5

        print("That's a great sign!")
        print()
        print("Sometimes outgrowing a role is a sign that it's time to start looking toward the next horizon.")
        print()
        print("Let's see what's making you feel ready for that next step.")
        print("""

1. I don't feel challenged anymore
2. There aren't enough opportunities to grow where I am
3. I've stopped learning new things
4. I don't have enough opportunities to take on more responsibility
5. I don't feel like I'm reaching my full potential
6. I'm not sure

""")

        need = get_valid_input(
            ["1", "2", "3", "4", "5", "6"],
            "Please enter a valid option (1-6)."
        )

        print()

        if need == "1":
            user_needs["Growth"] = "lack_of_challenge"

            print("""

That can be a strong signal that you're ready for something new.

Growth often happens when we're challenged, learning, and pushing beyond what feels familiar.

When work no longer provides that challenge, it's natural to start looking for the next opportunity to grow.

Let's explore what that next challenge might look like for you.

""")

        elif need == "2":
            user_needs["Growth"] = "growth_opportunities"

            print("""

That can be frustrating.

It's difficult to stay excited about your future when you feel like you've run out of room to grow.

Wanting new opportunities doesn't mean you're unhappy where you are. It often means you're ready for something more.

Let's explore what that next step might look like for you.

""")

        elif need == "3":
            user_needs["Growth"] = "skill_development"

            print("""

That makes a lot of sense.

Many people feel energized when they're learning, improving, and discovering new things.

When that growth slows down, it's natural to start wondering whether there's another challenge waiting around the corner.

Let's explore what that next opportunity to learn might look like for you.

""")

        elif need == "4":
            user_needs["Growth"] = "leadership_growth"

            print("""

That can be frustrating.

Many people reach a point where they're ready to take on more responsibility, but their current role doesn't leave much room to grow.

Wanting greater responsibility is often a sign that you're ready for new challenges and opportunities.

Let's explore where that growth might lead next.

""")
        
        elif need == "5":
            user_needs["Growth"] = "untapped_potential"

            print("""

That makes a lot of sense.

Few things are more frustrating than feeling like you have more to offer than your current role allows.

Recognizing your potential is often the first step toward finding new opportunities to use it.

Let's explore what that next level of growth might look like for you.

""")

        elif need == "6":
            user_needs["Growth"] = "unclear"

            print("""

That's completely okay.

You don't need to have your next step completely figured out to know you're ready for one.

Many people realize they've outgrown a role long before they know exactly what they want to do next.

Let's keep exploring and see what stands out to you.

""")

    elif answer == "6":
        user_profile["Well_being"] += 5

        print("That can be difficult to carry day after day.")
        print()
        print("Work is only one part of life, and it shouldn't come at the expense of your well-being.")
        print()
        print("Let's take a look at what's affecting you the most.")
        print("""

1. I'm feeling burned out
2. Work is causing me too much stress
3. My mental health is suffering
4. My physical health is suffering
5. I'm constantly exhausted
6. I'm not sure

""")

        need = get_valid_input(
            ["1", "2", "3", "4", "5", "6"],
            "Please enter a valid option (1-6).")        

        print()

        if need == "1":
            user_needs["Well_being"] = "burnout"

            print("""

That can be incredibly draining.

Burnout has a way of making even things we once enjoyed feel overwhelming.

Recognizing it is often the first step toward making a positive change.

Let's explore what a healthier balance might look like for you.

""")

        elif need == "2":
            user_needs["Well_being"] = "stress"

            print("""

That can be difficult to carry.

When stress becomes a constant part of your day, even small challenges can start feeling much bigger than they are.

It's understandable to want a path that feels healthier and more sustainable.

Let's explore what that might look like for you.

""")

        elif need == "3":
            user_needs["Well_being"] = "mental_health"

            print("""

That can be incredibly difficult.

When work starts affecting your mental well-being, it can become harder to feel present, focused, and engaged in other parts of life.

It's completely understandable to want something that feels healthier and more sustainable.

Let's explore what that might look like for you.

""")

        elif need == "4":
            user_needs["Well_being"] = "physical_health"

            print("""

That can be difficult to ignore.

Our physical well-being affects nearly every part of our lives, which is why it's important to pay attention when work begins taking a toll on it.

It's completely understandable to want something that feels healthier and more sustainable.

Let's explore what that might look like for you.

""")
            
        elif need == "5":
            user_needs["Well_being"] = "exhaustion"

            print("""

That can be incredibly draining.

When exhaustion becomes a constant part of life, even everyday tasks can start feeling harder than they should.

It's understandable to want something that leaves more room to recover and recharge.

Let's explore what that might look like for you.

""")

        elif need =="6":
            user_needs["Well_being"] = "unclear"

            print("""
            
That's completely okay.

You don't need to have everything figured out to know that something isn't working the way it should.

Part of this journey is understanding what's affecting your well-being and what might help improve it.

Let's keep exploring and see what we discover together.

""")

        
        print("I have a better understanding of what brought you here.")
        print()

        print("Everyone's career journey is different.")
        print()

        print("To make sure the opportunities we explore fit your situation, I'd like to learn a little more about your background.")
        print()

career_profile = {}

print("What kind of work are you doing today (or most recently)?")
career_profile["current_work"] = input("> ").strip()

print()

career_profile["experience"] = ask_menu(
    "How much experience do you have in that work?",
    [
        "Less than 2 years",
        "2-5 years",
        "6-10 years",
        "More than 10 years"
    ]
)

print(career_profile)  # temporary for testing

            