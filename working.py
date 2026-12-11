# Career Compass
# Create by: Nate Hudson 10/2026

import random

def get_valid_input(valid_options, error_message):
    answer = input("> ").strip()

    while answer not in valid_options:
        print(error_message)
        answer = input("> ").strip()

    return answer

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

""")
        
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

        need = get_valid_input(["1", "2", "3", "4", "5", "6"],
                               "Please enter a valid option (1-6).")        

        print()

        if need == "1":
            user_profile["Well_being"] = "burnout"

            print("""

That can be incredibly draining.

Burnout has a way of making even things we once enjoyed feel overwhelming.

Recognizing it is often the first step toward making a positive change.

Let's explore what a healthier balance might look like for you.

""")

        elif need == "2":
            user_profile["Well_being"] = "stress"

            print("""

That can be difficult to carry.

When stress becomes a constant part of your day, even small challenges can start feeling much bigger than they are.

It's understandable to want a path that feels healthier and more sustainable.

Let's explore what that might look like for you.

""")

        elif need == "3":
            user_profile["Well_being"] = "mental_health"

            print("""

That can be incredibly difficult.

When work starts affecting your mental well-being, it can become harder to feel present, focused, and engaged in other parts of life.

It's completely understandable to want something that feels healthier and more sustainable.

Let's explore what that might look like for you.

""")

        elif need == "4":
            user_profile["Well_being"] = "physical_health"

            print("""

That can be difficult to ignore.

Our physical well-being affects nearly every part of our lives, which is why it's important to pay attention when work begins taking a toll on it.

It's completely understandable to want something that feels healthier and more sustainable.

Let's explore what that might look like for you.

""")
            
        elif need == "5":
            user_profile["Well_being"] = "exhaustion"

            print("""

That can be incredibly draining.

When exhaustion becomes a constant part of life, even everyday tasks can start feeling harder than they should.

It's understandable to want something that leaves more room to recover and recharge.

Let's explore what that might look like for you.

""")

        elif need =="6":
            user_profile["Well_being"] = "unclear"

            print("""
            
That's completely okay.

You don't need to have everything figured out to know that something isn't working the way it should.

Part of this journey is understanding what's affecting your well-being and what might help improve it.

Let's keep exploring and see what we discover together.

""")


        
elif choice == "2":
        print("Now we're talking! Let's see what we can do to get you to the next level.")
        print()
        print("What would make you feel most successful one year from now?")
        print()
        print("1. Earning significantly more than I do today")
        print("2. Having more time and energy outside of work")
        print("3. Feeling that my work makes a meaningful difference")
        print("4. Feeling secure in my job and career path")
        print("5. Taking on new challenges and responsibilities")
        print("6. Feeling healthier and less stressed overall")
        print()

        answer = input("> ").strip()

        while answer not in ["1", "2", "3", "4", "5", "6"]:
            print("Please enter a valid option (1-6).")
            answer = input("> ").strip()

        print()

        if answer == "1":
            user_profile["Income"] += 5

            print("Improving your financial situation appears to be an important part of your definition of success.")
            print()
            print("Let's explore opportunities that can help increase your earning potential.")

        elif answer == "2":
            user_profile["Work_life_balance"] += 5

            print("Having more time and energy outside of work can have a meaningful impact on overall quality of life.")
            print()
            print("Let's explore opportunities that may provide greater balance and flexibility.")

        elif answer == "3":
            user_profile["Purpose"] += 5
        
            print("Making a meaningful contribution appears to be an important to you.")
            print()
            print("Let's explore opportunities that align with the impact you'd like to have.")
        
        elif answer == "4":
            user_profile["Job_security"] += 5

            print("Feeling secure about your future can provide confidence and peace of mind.")
            print()
            print("Let's explore opportunities that may provide greater stability and security.")
    
        elif answer == "5":
            user_profile["Growth"] += 5

            print("Continued growth and new challenges can be energizing and rewarding.")
            print()
            print("Let's explore opportunities that may provide new challenges and responsibilities.")
    
        elif answer == "6":
            user_profile["Well-being"] += 5

            print("Prioritizing your health and well-being is important for long-term success.")
            print()
            print("Let's explore opportunities that may provide a healthier work environment and reduce stress.")

elif choice == "3":
    print("Imagine you receive a job offer tomorrow.")
    print()
    print("What's the biggest reason you're smiling on the drive home?")
    print()
    print("1. The pay would open up new possibilities for me")
    print("2. I'd finally have a better balance between work and personal life")
    print("3. The work feels like something I'd be proud to be part of")
    print("4. It feels like a secure step forward for my future")
    print("5. I'd have room to learn and grow and challenge myself")
    print("6. I think I'd be happier there")
    print()
    
    answer = input("> ").strip()

    while answer not in ["1", "2", "3", "4", "5", "6"]:
        print("Please enter a valid option (1-6).")
        answer = input("> ").strip()
    print()

    if answer == "1":
        user_profile["Income"] += 5

        print("It's easy to understand why that would put a smile on your face.")
        print()
        print("Let's look at opportunities that could make a meaningful difference in your financial future.")

    elif answer == "2":
        user_profile["Work_life_balance"] += 5

        print("Work is important, but so is everything waiting for you outside of it.")
        print()
        print("Let's get you in a job that gives you the best of both worlds.")

    elif answer == "3":
        user_profile["Purpose"] += 5

        print("It sounds like the work itself matters just as much as the paycheck.")
        print()
        print("Let's target the job that'll fulfill your sense of purpose.")

    elif answer == "4":
        user_profile["Job_security"] += 5

        print("It sounds like you're looking for something you can build on, not just something to get you by.")
        print()
        print("Let's track down companies that offer the security your future can depend on.")

    elif answer == "5":
        user_profile["Growth"] += 5

        print("New challenges often lead to new possibilities.")
        print()
        print("With energy like that, you have nowhere to go but up! Let's find a job that can help you grow and thrive.")


    elif answer == "6":
        user_profile["Well-being"] += 5

        print("Feeling happier and less stressed is a goal worth taking seriously.")
        print()
        print("Let's venture down a path that results in a healthier future.")
    
elif choice == "4":
    print("Imagine a hiring manager is looking at your resume right now.")
    print()
    print("What are you hoping they see?")
    print()
    print("1. Ambition and potential")
    print("2. Maturity and a healthy perspective on work")
    print("3. Purpose and enthusiasm")
    print("4. Reliability and commitment")
    print("5. Curiosity and a desire to grow")
    print("6. Self-awareness and healthy priorities")
    print()

    answer = input("> ").strip()

    while answer not in ["1", "2", "3", "4", "5", "6"]:
        print("Please enter a valid option (1-6).")
        answer = input("> ").strip()
    print()

    if answer == "1":
        user_profile["Income"] += 5

        print("Many people have more potential than their resume currently shows.")
        print()
        print("That's an important thing to keep in mind moving forward.")

    elif answer == "2":
        user_profile["Work_life_balance"] += 5

        print("Work is only one part of a well-lived life.")
        print()
        print("That's a valuable perspective to bring into a job search.")

    elif answer == "3":
        user_profile["Purpose"] += 5

        print("It's not just about finding a job.")
        print()
        print("Finding work that matters to you, keeps you engaged.")

    elif answer == "4":
        user_profile["Job_security"] += 5

        print("It sounds like you're thinking beyond your next job and focusing on your future.")
        print()
        print("That's an important consideration.")

    elif answer == "5":
        user_profile["Growth"] += 5

        print("Growth often begins with curiosity.")
        print()
        print("That's a valuable trait to carry into any opportunity.")

    elif answer == "6":
        user_profile["Well-being"] += 5

        print("A career should support life, not compete with it.")
        print()
        print("I'm glad you called that out!")

elif choice == "5":
    print("As you prepare for this interview, what outcome matters most to you?")
    print()
    print("1. An opportunity that could improve my financial future")
    print("2. A position that would better fit my life outside of work")
    print("3. The chance to do work I can genuinely feel good about")
    print("4. A position I can see myself in years from now")
    print("5. An opportunity to continue learning and  growing")
    print("6. A role that supports the life I want to build")
    print()

    answer = input("> ").strip()

    while answer not in ["1", "2", "3", "4", "5", "6"]:
        print("Please enter a valid option (1-6).")
        answer = input("> ").strip()
    print()

    if answer == "1":
       user_profile["Income"] += 5

       print("A stronger financial future can create opportunities in many areas of life")
       print()
       print("That's an important goal to keep in mind.")

    elif answer == "2":
        user_profile["Work_life_balance"] += 5

        print("The best opportunities don't just fit your career goals.")
        print()
        print("They fit your life as well.")

    elif answer == "3":
        user_profile["Purpose"] += 5

        print("Doing work you genuinely believe in can make a big difference in day-to -day satisfaction.")
        print()
        print("That's worth paying attention to.")

    elif answer == "4":
        user_profile["Job_security"] += 5

        print("It sounds like you're thinking about the long game, not just the next step.")
        print()
        print("That's a valuable perspective to have.")

    elif answer == "5":
        user_profile["Growth"] += 5

        print("You seem motivated by progress and the chance to keep moving forward.")
        print()
        print("That's a powerful mindset to bring into any opportunity.")

    elif answer == "6":
        user_profile["Well-being"] += 5

        print("A career should support the life you're trying to build.")
        print()
        print("I'm glad you called that out.")

elif choice == "6":
    print("As you think about furthering your education, what's the biggest reward you are looking for?")
    print()
    print("1. New financial opportunities")
    print("2. More freedom and flexibility")
    print("3. Work that feels meaningful")
    print("4. Greater stability and security")
    print("5. Personal and personal growth")
    print("6. A healthier and more fulfilling life")
    print()
    
    education_choice = input("> ").strip()

    while education_choice not in ["1", "2", "3", "4", "5", "6"]:
        print("Please enter a valid option (1-6).")
        education_choice = input("> ").strip()
    print()

    if education_choice == "1":
        user_profile["Income"] += 5

        print("Education is often an investment in future opportunities.")
        print()
        print("It's helpful to know that financial growth is an important goal for you.")

    elif education_choice == "2":
        user_profile["Work_life_balance"] += 5

        print("Success isn't only measured by what you earn.")
        print()
        print("Having more freedom and flexibility can be just as valuable.")

    elif education_choice == "3":
        user_profile["Purpose"] += 5

        print("Feeling like work has purpose matters to a lot of people.")
        print()
        print("It sounds like it matters to you as well.")

    elif education_choice == "4":
        user_profile["Job_security"] += 5

        print("Many people pursue education because they're think about the future.")
        print()
        print("Stability and security are powerful motivators.")

    elif education_choice == "5":
        user_profile["Growth"] += 5

        print("You seem motivated be the opportunity to keep learning and developing.")
        print()
        print("That's a valuable mindset to carry forward.")

    elif education_choice == "6":
        user_profile["Well-being"] += 5

        print("A good career should support the life you're trying to build.")
        print()
        print("That's worth keeping in mind.")

elif choice == "7":
    print("That's okay. Many people come to Career Compass because they're looking for clarity.")
    print()
    print("Which of these sounds most like what you're looking for?")
    print()
    print("1. A clearer picture of how to improve my financial future")
    print("2. More balance between work and the rest of my life")
    print("3. Work that feels purposeful and worthwhile")
    print("4. More confidence about my future")
    print("5. Opportunities to learn and grow")
    print("6. A career that feels like a better fit overall")
    print()

    answer = input("> ").strip()

    while answer not in ["1", "2", "3", "4", "5", "6"]:
        print("Please enter a valid option (1-6).")
        answer = input("> ").strip()
    print()

    if answer == "1":
        user_profile["Income"] += 5

        print("A stronger financial future can open the door to new possibilities.")
        print()
        print("It's helpful to know that's important to you.")
    
    elif answer == "2":
        user_profile["Work_life_balance"] += 5

        print("Finding balance can have a huge impact on overall quality of life.")
        print()
        print("It's helpful to know that's what you're looking for.")
        
    elif answer == "3":
        user_profile["Purpose"] += 5

        print("Meaningful work can make a big difference in long-term satisfaction.")
        print()
        print("That's a valuable thing to understand about yourself.")
        
    elif answer == "4":
        user_profile["Job_security"] += 5

        print("Wanting more confidence about the future is completely understandable.")
        print()
        print("We'll keep that in mind as we continue.")
        
    elif answer == "5":
        user_profile["Growth"] += 5

        print("It sounds like you're motivated by learning and continuous improvement.")
        print()
        print("That's a valuable quality to build on.")
    
    elif answer == "6":
        user_profile["Well-being"] += 5

        print("Finding a career that feels like a better fit can positively affect many areas of life.")
        print()
        print("Sounds like you have an understanding of what you need to be the best you!")

print()
print()
print()    
print()    
print("This section is still under construction.")
print()
print()
print()
print()

print()
print("How much additional education are you willing to pursue?")
print()
print("1. None")
print("2. Certification")
print("3. Associate Degree")
print("4. Bachelor's Degree")
print("5. Master's Degree")

education = input("> ").strip()

while education not in ["1", "2", "3", "4", "5"]:
    print("Please enter a valid option (1-5).")
    education = input("> ").strip()

print()
print("Which type of work sounds most appealing to you?")
print()
print("1. Solving problems")
print("2. Helping people")
print("3. Leading and organizing")
print("4. Building or repairing things")
print("5. Analyzing information")
print("6. Creating or designing")
print("7. I'm not sure")

work_type = input("> ").strip()

while work_type not in ["1", "2", "3", "4", "5", "6", "7"]:
    print("Please enter a valid option (1-7).")
    work_type = input("> ").strip()

print()
print("Imagine it's Monday morning and you're actually looking forward to work.")
print()
print("Which of these sounds most like the reason?")
print()
print("Select all that apply.")
print("Separate multiple answers with commas.")
print()
print("1. There's a challenge waiting for me")
print("2. I get to help people")
print("3. I get to work with good people")
print("4. I'll learn something new")
print("5. I'll build or create something real")
print("6. Every day is a little different")
print("7. I'm not sure")

reason = input("> ").strip()

valid_reasons = ["1", "2", "3", "4", "5", "6", "7"]

reason_list = [item.strip() for item in reason.split(",")]

while not all(item in valid_reasons for item in reason_list):
    print("Select all that apply, separated by commas.")
    print("Example: 1,4,5")
    reason = input("> ").strip()
    reason_list = [item.strip() for item in reason.split(",")]

duplicates = []

duplicate_messages = [
    "Looks like you selected option {} more than once. I'll assume you're extra enthusiastic about that one.",
    "I noticed you picked option {} twice. I'm not counting it twice, but I admire the commitment.",
    "Option {} seems to have made quite an impression.",
    "I'll only count option {} once, but I appreciate the passion.",
    "Career Compass noticed option {} showed up more than once. Good choice."
]

for item in reason_list:
    if reason_list.count(item) > 1 and item not in duplicates:
        duplicates.append(item)

for duplicate in duplicates:
    print()
    print(random.choice(duplicate_messages).format(duplicate))

reason_list = list(dict.fromkeys(reason_list))

print()
print("Thanks. I'm starting to get a better sense of what you're looking for.")
print()
print()
print()
print("User Profile")
print("------------")

for trait, score in user_profile.items():
    print(f"{trait}: {score}")
    print()
    print()

