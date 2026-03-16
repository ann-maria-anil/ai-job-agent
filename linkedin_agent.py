import asyncio
from browser_use import Agent
from urllib.parse import quote


def build_linkedin_url(role_query, experience_level, industry):

    # Build search keywords
    search_string = f"{role_query} {industry}".strip()
    encoded_keywords = quote(search_string)

    # Set location to India
    location = quote("India")

    # Experience filter mapping
    exp_map = {
        "entry": "1",
        "intern": "1",
        "junior": "2",
        "mid": "3",
        "senior": "4",
        "lead": "5"
    }

    exp_code = ""

    for key in exp_map:
        if key in experience_level.lower():
            exp_code = exp_map[key]
            break

    # Build LinkedIn search URL
    url = f"https://www.linkedin.com/jobs/search/?keywords={encoded_keywords}&location={location}"

    if exp_code:
        url += f"&f_E={exp_code}"

    return url


async def open_linkedin_jobs(role_query, experience_level, industry):

    jobs_url = build_linkedin_url(role_query, experience_level, industry)

    task = f"""
Open LinkedIn.

If login appears, wait for the user to login manually.

Then navigate to this job search page:
{jobs_url}

Wait until the job cards appear on the left sidebar.

Look at the FIRST 5 job cards.

For each job extract:
- job title
- company name
- short description
- job link

Return the results EXACTLY in this format:

title | company | description | link
title | company | description | link
title | company | description | link
title | company | description | link
title | company | description | link

Return ONLY these 5 lines.
Do not return JSON.
Do not add extra text.
"""

    agent = Agent(
        task=task,
        headless=False,
        keep_alive=True,
        close_browser_on_finish=False,
        use_judge=False
    )

    result = await agent.run()

    return result