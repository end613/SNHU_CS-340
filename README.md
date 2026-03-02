# SNHU_CS-340
Client/Server Development

How do you write programs that are maintainable, readable, and adaptable?

I prioritize keeping things simple and organized. In my first project, I made a reusable tool that handles all the behind-the-scenes work with the database. This tool is like a helper that can create, read, update, and delete data, and it's written in Python. Instead of putting all the database code directly into the main application in my second project, I connected the different parts of the application to this separate helper tool. This way, everything is neat and easy to manage.

This change made the code a lot easier to work with and understand. By keeping the dashboard logic simple and focused on how users interact with the system and what data they see, and having a separate CRUD module to handle all the communication with the database, things got much more organized. Now, if I need to make changes to how users log in, update the database queries, or make error handling better, I can do all that in one place without having to redo the whole dashboard.

This approach made the application more flexible. We could easily use the same basic building blocks in a different project, like a web app, a mobile app, or even a tool that runs from the command line. Later on, we could add more features like tracking what's happening, checking that everything is working right, or even turning it into a smaller service that lots of other systems can use.

How do I approach a problem as a computer scientist?

I start every data analysis challenge by trying to determine the needs of the client and breaking down the request into its smallest, most basic components. In this scenario, the client requested that I return the filtered animal data, filtered and interactive maps and to create dynamic filtering and linking through the use of a dashboard. After about a couple minutes of thought, the following ideas came to mind:
- What data is required?
- How should it be filtered?
- Where should logic live (database vs. application layer)?
- How will the user interact with the system?

This assignment required us to think a bit more about the architecture of a system than we have so far. In other classes and assignments we would write the code that is required in the assignment description and it would usually involve looping over some data structure, and an HTTP request to get the data that our application needs. In this assignment we have to really think like application architects and design the features and components of a system. They asked us to design the client side application that would be used to view restaurant reviews and also asked us to design the MongoDB query that would be used to pull the data needed to populate the client side app. They also asked us to design the single page application that would pull in new data based on a change in criteria in the UI.

In the future, I would continue using this layered approach:
- Design database schemas intentionally.
- Keep database logic modular.
- Use aggregation pipelines when computation belongs in the database layer.
- Design dashboards or applications to consume clean, structured data.

What do computer scientists do, and why does it matter?

We as Computer scientists try to make meaningful output from mundane input. The data at the small animal shelter in Treviso was never intended to be stored, it was meant to be used. Creating a program to aid a small animal shelter is a straightforward task, but making the data at the shelter meaningful to an organisation such as Grazioso Salvare is a much more complex task.

By building a searchable and interactive dashboard:
- The company can quickly identify dogs that meet specific training criteria.
- They can visualize geographic data for decision-making.
- They can reduce manual filtering and analysis time.

This improves efficiency, accuracy, and scalability.

CS, as viewed from a large scale, is important because it is the link between data and information. At this scale a large company needs good software to operate. A good database, a good interface to that database, can make a huge difference to the productivity of a company and consequently to its revenue.
