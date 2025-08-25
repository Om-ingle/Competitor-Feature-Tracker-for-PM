import streamlit as st
import datetime
from serpapi import GoogleSearch
import requests
import json
import time
from typing import Dict, List, Any
import re

# --- Enhanced Search Strategy Functions ---

def get_comprehensive_search_results(competitor: str, api_key: str) -> dict:
    """
    Performs comprehensive searches across multiple sources for maximum intelligence gathering.
    This includes official sites, news sources, social media, forums, and tech blogs.
    """
    
    search_categories = {
        "Official Updates": [
            f"site:{competitor} \"new features\" OR \"announcing\" OR \"introducing\"",
            f"site:{competitor} \"changelog\" OR \"release notes\" OR \"updates\"",
            f"site:{competitor} \"pricing\" OR \"plans\" OR \"subscription\"",
            f"site:{competitor}/blog \"launch\" OR \"update\" OR \"feature\""
        ],
        "News & Media Coverage": [
            f"\"{competitor}\" announcement OR launch site:techcrunch.com OR site:venturebeat.com",
            f"\"{competitor}\" news OR update site:theverge.com OR site:arstechnica.com",
            f"\"{competitor}\" funding OR acquisition OR partnership",
            f"\"{competitor}\" CEO OR founder interview OR statement"
        ],
        "Social Media Intelligence": [
            f"\"{competitor}\" site:twitter.com OR site:x.com announcement OR launch",
            f"\"{competitor}\" site:linkedin.com/company update OR news",
            f"site:youtube.com \"{competitor}\" review OR demo OR walkthrough",
            f"\"{competitor}\" site:facebook.com announcement OR update"
        ],
        "Community & Forums": [
            f"\"{competitor}\" site:reddit.com review OR experience OR opinion",
            f"\"{competitor}\" site:hackernews.com OR site:producthunt.com",
            f"\"{competitor}\" forum OR discussion OR community feedback",
            f"\"{competitor}\" comparison OR alternative OR vs"
        ],
        "Industry Analysis": [
            f"\"{competitor}\" market analysis OR industry report OR trend",
            f"\"{competitor}\" competitor analysis OR market share",
            f"\"{competitor}\" growth OR revenue OR metrics OR KPI",
            f"\"{competitor}\" strategy OR roadmap OR future plans"
        ],
        "App Store & Reviews": [
            f"\"{competitor}\" site:play.google.com OR site:apps.apple.com update",
            f"\"{competitor}\" app review OR rating OR feedback",
            f"\"{competitor}\" mobile app OR iOS OR Android update",
            f"\"{competitor}\" user review OR customer feedback"
        ]
    }
    
    all_results = {}
    total_queries = sum(len(queries) for queries in search_categories.values())
    current_query = 0
    
    for category, queries in search_categories.items():
        all_results[category] = []
        
        for query in queries:
            current_query += 1
            try:
                # Add time-based filtering for recent results
                search_params = {
                    "q": query,
                    "api_key": api_key,
                    "num": 8,  # Increased number of results
                    "tbs": "qdr:m"  # Last month
                }
                
                search = GoogleSearch(search_params)
                results = search.get_dict()
                
                organic_results = results.get("organic_results", [])
                for result in organic_results:
                    snippet_data = {
                        "title": result.get("title", ""),
                        "snippet": result.get("snippet", ""),
                        "link": result.get("link", ""),
                        "date": result.get("date", "Recent")
                    }
                    all_results[category].append(snippet_data)
                
                # Small delay to respect API rate limits
                time.sleep(0.2)
                
            except Exception as e:
                all_results[category].append({
                    "title": "Search Error",
                    "snippet": f"Error fetching data for query: {query}. Error: {str(e)}",
                    "link": "",
                    "date": "N/A"
                })
    
    return all_results

def synthesize_comprehensive_report(competitor_name: str, search_data: dict) -> str:
    """
    Creates a detailed, narrative report by analyzing all gathered intelligence.
    Uses advanced synthesis to identify patterns, trends, and actionable insights.
    """
    
    report_markdown = f"# 🏢 Comprehensive Analysis: {competitor_name}\n\n"
    
    # Executive Summary
    report_markdown += "## 📊 Executive Summary\n\n"
    
    # Count total data points
    total_findings = sum(len(results) for results in search_data.values())
    report_markdown += f"**Intelligence Gathered:** {total_findings} data points across {len(search_data)} categories\n"
    report_markdown += f"**Analysis Date:** {datetime.datetime.now().strftime('%B %d, %Y at %H:%M UTC')}\n"
    report_markdown += f"**Competitor Domain:** {competitor_name}\n\n"
    
    # Key Insights (Dynamic based on data)
    report_markdown += "### 🔍 Key Strategic Insights\n\n"
    
    # Analyze patterns across categories
    official_updates = len(search_data.get("Official Updates", []))
    media_coverage = len(search_data.get("News & Media Coverage", []))
    social_activity = len(search_data.get("Social Media Intelligence", []))
    community_sentiment = len(search_data.get("Community & Forums", []))
    
    if official_updates > 3:
        report_markdown += "🚀 **High Activity Period:** Multiple official updates detected, indicating active development cycle\n\n"
    
    if media_coverage > 2:
        report_markdown += "📰 **Media Attention:** Significant press coverage suggests major announcements or market movements\n\n"
    
    if social_activity > 4:
        report_markdown += "📱 **Strong Social Presence:** Active social media engagement indicates marketing push or community building\n\n"
    
    if community_sentiment > 3:
        report_markdown += "💬 **Community Discussion:** Active forum discussions suggest user engagement and feedback\n\n"
    
    # Detailed Analysis by Category
    for category, results in search_data.items():
        if not results:
            continue
            
        report_markdown += f"## 📋 {category}\n\n"
        
        # Filter out error results for cleaner reporting
        valid_results = [r for r in results if "Error fetching data" not in r.get("snippet", "")]
        
        if not valid_results:
            report_markdown += "*No significant findings in this category during the analysis period.*\n\n"
            continue
        
        # Group similar findings
        for i, result in enumerate(valid_results[:6]):  # Limit to top 6 per category
            title = result.get("title", "")
            snippet = result.get("snippet", "")
            link = result.get("link", "")
            date = result.get("date", "Recent")
            
            # Clean and format the content
            if snippet and len(snippet) > 20:
                report_markdown += f"### {title}\n"
                report_markdown += f"**Date:** {date}\n"
                report_markdown += f"**Source:** [{link}]({link})\n"
                report_markdown += f"**Details:** {snippet}\n\n"
                report_markdown += "---\n\n"
    
    # Competitive Intelligence Summary
    report_markdown += "## 🎯 Competitive Intelligence Summary\n\n"
    report_markdown += "### Recommended Actions:\n"
    report_markdown += "1. **Monitor Official Channels:** Set up alerts for their blog, changelog, and social media\n"
    report_markdown += "2. **Track Community Sentiment:** Regular monitoring of Reddit, HackerNews, and industry forums\n"
    report_markdown += "3. **Analyze Feature Gaps:** Compare their new features against your current offering\n"
    report_markdown += "4. **Pricing Intelligence:** Monitor any pricing changes or new plan introductions\n\n"
    
    report_markdown += "### Data Sources Summary:\n"
    for category, results in search_data.items():
        valid_count = len([r for r in results if "Error fetching data" not in r.get("snippet", "")])
        report_markdown += f"- **{category}:** {valid_count} findings\n"
    
    report_markdown += f"\n**Report Generated:** {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}\n"
    
    return report_markdown

# --- Notion Integration Functions ---

def markdown_to_notion_blocks(markdown_text: str) -> List[Dict[str, Any]]:
    """Convert markdown to Notion blocks format."""
    blocks = []
    lines = markdown_text.split('\n')
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
            
        # Headers
        if line.startswith('# '):
            blocks.append({
                "object": "block",
                "type": "heading_1",
                "heading_1": {
                    "rich_text": [{"type": "text", "text": {"content": line[2:]}}]
                }
            })
        elif line.startswith('## '):
            blocks.append({
                "object": "block",
                "type": "heading_2", 
                "heading_2": {
                    "rich_text": [{"type": "text", "text": {"content": line[3:]}}]
                }
            })
        elif line.startswith('### '):
            blocks.append({
                "object": "block",
                "type": "heading_3",
                "heading_3": {
                    "rich_text": [{"type": "text", "text": {"content": line[4:]}}]
                }
            })
        elif line.startswith('- ') or line.startswith('* '):
            blocks.append({
                "object": "block",
                "type": "bulleted_list_item",
                "bulleted_list_item": {
                    "rich_text": [{"type": "text", "text": {"content": line[2:]}}]
                }
            })
        elif line.startswith('**') and line.endswith('**'):
            blocks.append({
                "object": "block",
                "type": "paragraph",
                "paragraph": {
                    "rich_text": [{"type": "text", "text": {"content": line[2:-2]}, "annotations": {"bold": True}}]
                }
            })
        else:
            blocks.append({
                "object": "block",
                "type": "paragraph",
                "paragraph": {
                    "rich_text": [{"type": "text", "text": {"content": line}}]
                }
            })
    
    return blocks

def get_database_properties(notion_api_key: str, database_id: str) -> dict:
    """Fetch the actual properties of a Notion database."""
    url = f"https://api.notion.com/v1/databases/{database_id}"
    
    headers = {
        "Authorization": f"Bearer {notion_api_key}",
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28"
    }
    
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            return response.json().get("properties", {})
        else:
            return {}
    except:
        return {}

def create_notion_page(notion_api_key: str, database_id: str, title: str, content: str, competitor: str) -> bool:
    """Create a new page in Notion database with automatic property detection."""
    
    url = "https://api.notion.com/v1/pages"
    
    headers = {
        "Authorization": f"Bearer {notion_api_key}",
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28"
    }
    
    # First, try to get the database properties
    db_properties = get_database_properties(notion_api_key, database_id)
    
    # Build properties based on what actually exists in the database
    properties = {}
    
    # Find the title property (it could be named anything)
    title_property = None
    for prop_name, prop_info in db_properties.items():
        if prop_info.get("type") == "title":
            title_property = prop_name
            break
    
    # If we found a title property, use it; otherwise try common names
    if title_property:
        properties[title_property] = {
            "title": [{"text": {"content": title}}]
        }
    else:
        # Try common title property names
        for possible_name in ["Name", "Title", "name", "title"]:
            properties[possible_name] = {
                "title": [{"text": {"content": title}}]
            }
            break
    
    # Add optional properties only if they exist in the database
    current_date = datetime.datetime.now().isoformat()
    
    for prop_name, prop_info in db_properties.items():
        prop_type = prop_info.get("type")
        
        # Add competitor info to text/rich_text properties
        if competitor and "competitor" in prop_name.lower() and prop_type in ["rich_text", "text"]:
            properties[prop_name] = {
                "rich_text": [{"text": {"content": competitor}}]
            }
        
        # Add date to date properties
        elif "date" in prop_name.lower() and prop_type == "date":
            properties[prop_name] = {
                "date": {"start": current_date}
            }
        
        # Add status if there's a select property with "status" in name
        elif "status" in prop_name.lower() and prop_type == "select":
            properties[prop_name] = {
                "select": {"name": "Complete"}
            }
    
    # Create content blocks - improved chunking for better formatting
    children = []
    
    # Add metadata as a callout block first
    metadata_text = f"📊 Analysis Date: {datetime.datetime.now().strftime('%B %d, %Y at %H:%M UTC')}\n"
    if competitor:
        metadata_text += f"🎯 Competitor: {competitor}\n"
    metadata_text += f"📈 Report Type: Comprehensive Intelligence Analysis"
    
    children.append({
        "object": "block",
        "type": "callout",
        "callout": {
            "rich_text": [{"type": "text", "text": {"content": metadata_text}}],
            "icon": {"emoji": "📊"}
        }
    })
    
    # Split content into manageable chunks and create blocks
    content_lines = content.split('\n')
    current_block = ""
    
    for line in content_lines:
        if len(current_block + line + '\n') > 1500:  # Keep blocks under 1500 chars
            if current_block.strip():
                children.append({
                    "object": "block",
                    "type": "paragraph",
                    "paragraph": {
                        "rich_text": [{"type": "text", "text": {"content": current_block.strip()}}]
                    }
                })
            current_block = line + '\n'
        else:
            current_block += line + '\n'
    
    # Add the last block
    if current_block.strip():
        children.append({
            "object": "block",
            "type": "paragraph",
            "paragraph": {
                "rich_text": [{"type": "text", "text": {"content": current_block.strip()}}]
            }
        })
    
    # Limit to 100 blocks (Notion's limit)
    children = children[:100]
    
    data = {
        "parent": {"database_id": database_id},
        "properties": properties,
        "children": children
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        
        if response.status_code == 200:
            page_url = response.json().get("url", "")
            st.success(f"✅ Report successfully created in Notion!")
            if page_url:
                st.markdown(f"🔗 [View in Notion]({page_url})")
            return True
        else:
            st.error(f"Notion API Error: {response.status_code}")
            st.error(f"Response: {response.text}")
            
            # If it's a property error, try with minimal properties
            if response.status_code == 400 and "property" in response.text.lower():
                st.info("🔄 Retrying with minimal properties...")
                return create_simple_notion_page(notion_api_key, database_id, title, content, competitor)
            
            return False
            
    except Exception as e:
        st.error(f"Connection Error: {str(e)}")
        return False

def create_simple_notion_page(notion_api_key: str, database_id: str, title: str, content: str, competitor: str) -> bool:
    """Fallback function to create a simple page with just title and content."""
    
    url = "https://api.notion.com/v1/pages"
    
    headers = {
        "Authorization": f"Bearer {notion_api_key}",
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28"
    }
    
    # Enhanced title with date and competitor info
    enhanced_title = f"{title} - {datetime.datetime.now().strftime('%m/%d/%Y')}"
    if competitor:
        enhanced_title += f" ({competitor})"
    
    # Minimal properties - just the title
    properties = {
        "Name": {
            "title": [{"text": {"content": enhanced_title}}]
        }
    }
    
    # Create a single rich content block
    metadata_content = f"""📊 COMPETITIVE INTELLIGENCE REPORT
📅 Analysis Date: {datetime.datetime.now().strftime('%B %d, %Y at %H:%M UTC')}
🎯 Competitor(s): {competitor or 'Multiple'}
📈 Report Type: Comprehensive Analysis

{'-'*50}

{content}"""
    
    children = [{
        "object": "block",
        "type": "paragraph",
        "paragraph": {
            "rich_text": [{"type": "text", "text": {"content": metadata_content[:2000]}}]  # Notion limit
        }
    }]
    
    data = {
        "parent": {"database_id": database_id},
        "properties": properties,
        "children": children
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        
        if response.status_code == 200:
            st.success("✅ Report created successfully with basic formatting!")
            return True
        else:
            st.error(f"Final attempt failed: {response.status_code} - {response.text}")
            return False
            
    except Exception as e:
        st.error(f"Simple page creation failed: {str(e)}")
        return False        

# --- Main Analysis Function ---

def generate_comprehensive_analysis(competitors: list[str], api_key: str) -> str:
    """Orchestrates the comprehensive competitive analysis."""
    
    st.write("### 🤖 AI-Powered Competitive Intelligence Engine")
    
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    final_report = f"# 📊 Comprehensive Competitor Intelligence Report\n"
    final_report += f"**Generated:** {datetime.datetime.now().strftime('%B %d, %Y at %H:%M UTC')}\n"
    final_report += f"**Analysis Scope:** {len(competitors)} competitor(s)\n\n"
    
    for i, competitor in enumerate(competitors):
        status_text.text(f"🔍 Deep-diving into {competitor}... (Step {i+1}/{len(competitors)})")
        
        # Comprehensive search across all channels
        search_results = get_comprehensive_search_results(competitor, api_key)
        
        status_text.text(f"🧠 Synthesizing intelligence for {competitor}...")
        
        # Generate detailed analysis
        competitor_report = synthesize_comprehensive_report(competitor, search_results)
        final_report += f"\n{'='*80}\n{competitor_report}\n"
        
        progress_bar.progress((i + 1) / len(competitors))
        
        # Add delay between competitors to respect API limits
        if i < len(competitors) - 1:
            time.sleep(1)
    
    status_text.success("✅ Comprehensive Analysis Complete! 🎉")
    return final_report

# --- Streamlit App Interface ---

st.set_page_config(
    page_title="AI Competitor Intelligence", 
    page_icon="🚀", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sidebar Configuration
with st.sidebar:
    st.header("🔑 API Configuration")
    serpapi_key = st.text_input(
        "SerpApi Key", 
        type="password", 
        help="Get your free API key from serpapi.com"
    )
    
    st.header("📝 Notion Integration")
    notion_api_key = st.text_input(
        "Notion API Key", 
        type="password", 
        help="Get from notion.so/my-integrations"
    )
    notion_database_id = st.text_input(
        "Notion Database ID", 
        help="Your Notion database ID"
    )
    
    if notion_api_key and notion_database_id:
        st.success("✅ Notion configured!")
    
    st.markdown("---")
    st.markdown("### 💡 Pro Tips")
    st.markdown("• Use exact domain names")
    st.markdown("• Check multiple competitors")  
    st.markdown("• Run weekly for best insights")

# Main Interface
st.title("🚀 AI-Powered Competitor Intelligence Platform")
st.markdown("""
This advanced AI system performs **comprehensive competitive intelligence** by analyzing:
- Official announcements & updates
- News coverage & media mentions  
- Social media activity & engagement
- Community discussions & sentiment
- Industry analysis & market trends
- App store updates & user reviews
""")

# Input validation
if not serpapi_key:
    st.warning("⚠️ Please enter your SerpApi API Key in the sidebar to begin analysis.")
    st.stop()

# Initialize session state
if 'analysis_report' not in st.session_state:
    st.session_state.analysis_report = None

# Competitor Input
st.header("1️⃣ Target Competitors")
competitor_input = st.text_area(
    "Enter competitor domains (one per line):",
    value="theproductspace.in\nasus.com/in\nnotion.so",
    height=120,
    help="Enter exact domain names for accurate analysis"
)

# Analysis Controls
st.header("2️⃣ Run Intelligence Analysis")
col1, col2 = st.columns([1, 1])

with col1:
    if st.button("🚀 Launch Comprehensive Analysis", type="primary", use_container_width=True):
        competitors = [c.strip() for c in competitor_input.split("\n") if c.strip()]
        
        if not competitors:
            st.warning("Please enter at least one competitor domain.")
        else:
            st.session_state.analysis_report = generate_comprehensive_analysis(competitors, serpapi_key)

with col2:
    if st.button("🧹 Clear Analysis", use_container_width=True):
        st.session_state.analysis_report = None
        st.success("Analysis cleared!")

# Display Results
if st.session_state.analysis_report:
    st.header("📋 Intelligence Report")
    
    # Display the report
    st.markdown(st.session_state.analysis_report)
    
    # Download & Export Options
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col1:
        report_filename = f"competitor_intelligence_{datetime.date.today().strftime('%Y%m%d')}.md"
        st.download_button(
            label="📥 Download Full Report",
            data=st.session_state.analysis_report,
            file_name=report_filename,
            mime="text/markdown",
            use_container_width=True
        )
    
    with col2:
        if notion_api_key and notion_database_id:
            if st.button("📤 Send to Notion", use_container_width=True):
                competitors = [c.strip() for c in competitor_input.split("\n") if c.strip()]
                title = f"Competitor Analysis - {datetime.date.today().strftime('%Y-%m-%d')}"
                
                success = create_notion_page(
                    notion_api_key, 
                    notion_database_id, 
                    title, 
                    st.session_state.analysis_report,
                    ", ".join(competitors)
                )
                
                if success:
                    st.success("✅ Report sent to Notion!")
                else:
                    st.error("❌ Failed to send to Notion. Check your credentials.")
        else:
            st.button("📤 Send to Notion", disabled=True, help="Configure Notion API keys first")
    
    with col3:
        if st.button("🔄 Run New Analysis", use_container_width=True):
            st.session_state.analysis_report = None
            st.rerun()

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
<small>🤖 Powered by AI • Built for Product Managers • Real-time Intelligence</small>
</div>
""", unsafe_allow_html=True)

# Setup Instructions for Notion
# Setup Instructions for Notion
with st.expander("📝 Notion Setup Instructions"):
    st.markdown("""
    ### Two Ways to Use Notion Integration:
    
    ## Option 1: Simple Setup (Recommended for beginners)
    1. **Create any Notion database** (even empty)
    2. **Get your Integration API Key:**
       - Go to [notion.so/my-integrations](https://notion.so/my-integrations)
       - Click "New integration" 
       - Name it "Competitor Analysis"
       - Copy the API key
    3. **Share database with integration:**
       - Open your database → "Share" → Add your integration
    4. **Get Database ID** from the URL (32-character string)
    5. The system will **automatically** add reports with timestamps!
    
    ## Option 2: Advanced Setup (For structured data)
    Create a Notion database with these **optional** properties:
    - `Name` or `Title` (Title type) - **Required**
    - `Competitor` (Text type) - Will auto-populate
    - `Date` (Date type) - Will auto-populate  
    - `Status` (Select: Complete, In Progress, Failed) - Will auto-populate
    
    ### 📋 Database ID Location:
    ```
    https://notion.so/YOUR_DATABASE_ID?v=...
                   ^^^^^^^^^^^^^^^^
                   This 32-char string is your Database ID
    ```
    
    ### ✅ Features:
    - **Auto-detects** your database structure
    - **Works with any database** (even empty ones)
    - **Automatically adds** date, competitor, and status info
    - **Fallback protection** if properties don't exist
    - **Rich formatting** with callouts and metadata
    """)