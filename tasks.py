from crewai import Task
from tools import BaseTool
from agents import blog_researcher , blog_Writer , blog_superviser

research_task = Task(
  description= (
    "Conduct comprehensive research on the specified AI topic to gather detailed information "
    "about the step-by-step process of creating projects in that field. "
    "Your research should include:\n"
    "1. Current state and trends in the AI topic\n"
    "2. Required tools, frameworks, and technologies\n"
    "3. Step-by-step implementation process\n"
    "4. Best practices and common pitfalls\n"
    "5. Real-world examples and case studies\n"
    "6. Learning resources and tutorials\n\n"
    "Use the YouTube tool to search for relevant content from the specified channel "
    "and gather practical insights. Organize your findings in a structured format "
    "that can be easily used by the blog writer to create a comprehensive guide."
  ),
  expected_output= "A comprehensive report on the AI topic, including current state, required tools, and step-by-step implementation process.",
  agent= blog_researcher,
  tools = [BaseTool.yt_tool]
)

write_task = Task(
  description= (
    "Using the comprehensive research provided by the blog researcher, create a detailed, "
    "step-by-step guide for creating a project in the specified AI field. "
    "Your blog post should include:\n\n"
    "1. **Introduction** - Brief overview of the AI topic and what readers will learn\n"
    "2. **Prerequisites** - Required knowledge, tools, and software installations\n"
    "3. **Step-by-Step Implementation** - Detailed instructions with code examples where applicable\n"
    "4. **Best Practices** - Tips and recommendations for successful implementation\n"
    "5. **Troubleshooting** - Common issues and their solutions\n"
    "6. **Conclusion** - Summary and next steps for further learning\n\n"
    "Write in a clear, engaging style that makes complex AI concepts accessible to readers. "
    "Include practical examples, code snippets, and explanations that help readers understand "
    "not just what to do, but why each step is important. Use the YouTube tool to find "
    "additional visual content or tutorials that can complement your written guide."
  ),
  expected_output= "A comprehensive, well-structured blog post with step-by-step instructions for creating an AI project, including code examples and best practices.",
  agent= blog_Writer,
  tools= [BaseTool.yt_tool],
  output= 'new_blog_post.md'
)

supervise_task = Task(
  description= (
    "Review and enhance the blog post created by the blog writer to ensure it meets high "
    "editorial standards and provides maximum value to readers. Your supervision should include:\n\n"
    "1. **Technical Accuracy** - Verify all technical information, code examples, and AI concepts are correct\n"
    "2. **Content Completeness** - Ensure all necessary steps, prerequisites, and explanations are included\n"
    "3. **Clarity and Readability** - Improve sentence structure, eliminate jargon, and enhance flow\n"
    "4. **Logical Organization** - Verify the step-by-step process is logical and easy to follow\n"
    "5. **Practical Value** - Ensure readers can actually implement the project using the guide\n"
    "6. **Engagement** - Make the content more engaging and accessible to the target audience\n\n"
    "Provide specific feedback and make necessary revisions to transform the draft into a "
    "polished, professional blog post. Use the YouTube tool to verify any referenced content "
    "or find additional resources that could enhance the guide. Focus on maintaining the "
    "educational value while improving the overall quality and user experience."
  ),
  expected_output= "A polished, technically accurate, and well-structured blog post that provides clear, actionable guidance for creating AI projects.",
  agent= blog_superviser,
  tools= [BaseTool.yt_tool],
  output= 'final_blog_post.md'
)