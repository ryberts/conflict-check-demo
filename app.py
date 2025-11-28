import streamlit as st
from conflict_checker import perform_conflict_check, export_report, get_conflict_summary
from database import (
    get_all_clients, get_all_matters, get_matters_with_client_info,
    get_database_stats, add_client, add_matter, reset_demo_data
)
from demo_data import populate_demo_data
import pandas as pd
from datetime import datetime

def load_nunito_font():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Nunito:ital,wght@0,200..900;1,200..900&display=swap');

        /* Apply Nunito to all elements with high specificity */
        .stApp {
            font-family: 'Nunito', sans-serif;
        }

        /* Ensure headings also use the font */
        h1, h2, h3, h4, h5, h6 {
            font-family: 'Nunito', sans-serif !important;
        }

        /* You can add more selectors for specific elements if needed */
        p, div, span, label, button, .stButton>button {
             font-family: 'Nunito', sans-serif;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

# Load the font
load_nunito_font()

# Page configuration
st.set_page_config(
    page_title="Atty. RL Bertulfo CoIC",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 1rem 0;
    }
    .conflict-absolute {
        background-color: #ffebee;
        border-left: 5px solid #f44336;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 5px;
    }
    .conflict-potential {
        background-color: #fff8e1;
        border-left: 5px solid #ff9800;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 5px;
    }
    .conflict-clear {
        background-color: #e8f5e9;
        border-left: 5px solid #4caf50;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 5px;
    }
    .stat-box {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 10px;
        text-align: center;
    }
    .stat-number {
        font-size: 2rem;
        font-weight: bold;
        color: #1f77b4;
    }
    .stat-label {
        font-size: 1rem;
        color: #666;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'search_history' not in st.session_state:
    st.session_state.search_history = []

# Sidebar navigation
with st.sidebar:
    st.image("https://via.placeholder.com/150x50/1f77b4/ffffff?text=ConflictCheck", use_container_width=True)
    st.markdown("---")
    
    page = st.radio(
        "Navigation",
        ["🏠 Dashboard", "🔍 Conflict Check", "👥 Clients", "📁 Matters", "⚙️ Settings"],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    
    # Database stats in sidebar
    stats = get_database_stats()
    st.markdown("### 📊 Database Stats")
    st.metric("Total Clients", stats['total_clients'])
    st.metric("Active Clients", stats['active_clients'])
    st.metric("Total Matters", stats['total_matters'])
    st.metric("Active Matters", stats['active_matters'])
    
    st.markdown("---")
    st.markdown("**ConflictCheck Demo v1.0**")
    st.markdown("*Atty. RL Bertulfo @ Law*")

# Main content area
if page == "🏠 Dashboard":
    st.markdown('<div class="main-header">⚖️ ConflictCheck Demo</div>', unsafe_allow_html=True)
    st.markdown("Atty. Raymond Bertulfo's Conflict of Interest Checker")
    st.markdown("*Automated conflict detection for Noy Remon's Law Firm*")
    
    st.markdown("---")
    
    # Statistics overview
    stats = get_database_stats()
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="stat-box">
            <div class="stat-number">{stats['total_clients']}</div>
            <div class="stat-label">Total Clients</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="stat-box">
            <div class="stat-number">{stats['active_clients']}</div>
            <div class="stat-label">Active Clients</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="stat-box">
            <div class="stat-number">{stats['total_matters']}</div>
            <div class="stat-label">Total Matters</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="stat-box">
            <div class="stat-number">{stats['active_matters']}</div>
            <div class="stat-label">Active Matters</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Quick start guide
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🚀 Quick Start")
        st.markdown("""
        1. **Run a Conflict Check** - Go to 🔍 Conflict Check
        2. **Enter a name** - Try "John dela Cruz" or "ABC Corp"
        3. **Review results** - Check for absolute or potential conflicts
        4. **Export report** - Download the conflict check report
        """)
        
        if st.button("🔍 Start Conflict Check", use_container_width=True):
            st.info("👈 Click '🔍 Conflict Check' in the sidebar to start!")
    
    with col2:
        st.markdown("### 💡 Demo Features")
        st.markdown("""
        - ✅ Fuzzy name matching for Filipino names
        - ✅ Corporate entity alias detection
        - ✅ Opposing party conflict checks
        - ✅ Severity classification (Absolute/Potential)
        - ✅ Exportable conflict reports
        - ✅ Client & matter management
        """)
    
    st.markdown("---")
    
    # Recent matters
    st.markdown("### 📋 Recent Matters")
    matters = get_matters_with_client_info()
    if matters:
        df = pd.DataFrame(matters[:5], columns=[
            'Matter ID', 'Matter Title', 'Client', 'Opposing Party', 
            'Type', 'Status', 'Date Opened', 'Date Closed'
        ])
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("No matters found. Initialize demo data in Settings.")

elif page == "🔍 Conflict Check":
    st.markdown('<div class="main-header">🔍 Conflict of Interest Check</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Search interface
    col1, col2 = st.columns([3, 1])
    
    with col1:
        search_name = st.text_input(
            "Enter name to check for conflicts",
            placeholder="e.g., Juan dela Cruz, ABC Corporation, Maria Santos",
            help="Enter the name of a potential client or party to check against existing clients and matters"
        )
    
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        search_button = st.button("🔍 Check Conflicts", type="primary", use_container_width=True)
    
    # Sample searches
    st.markdown("**Try these sample searches:**")
    sample_col1, sample_col2, sample_col3, sample_col4 = st.columns(4)
    
    with sample_col1:
        if st.button("John dela Cruz", use_container_width=True):
            search_name = "John dela Cruz"
            search_button = True
    
    with sample_col2:
        if st.button("ABC Corp", use_container_width=True):
            search_name = "ABC Corp"
            search_button = True
    
    with sample_col3:
        if st.button("Maria Santos", use_container_width=True):
            search_name = "Maria Santos"
            search_button = True
    
    with sample_col4:
        if st.button("New Client", use_container_width=True):
            search_name = "New Client"
            search_button = True
    
    st.markdown("---")
    
    # Perform conflict check
    if search_button and search_name:
        with st.spinner(f"🔍 Checking conflicts for '{search_name}'..."):
            result = perform_conflict_check(search_name)
            
            # Add to search history
            st.session_state.search_history.insert(0, {
                'name': search_name,
                'timestamp': datetime.now(),
                'severity': result.get_severity()
            })
            
            # Display results
            severity = result.get_severity()
            
            if "ABSOLUTE" in severity:
                st.markdown(f"""
                <div class="conflict-absolute">
                    <h2>🔴 ABSOLUTE CONFLICT DETECTED</h2>
                    <p><strong>Search Name:</strong> {search_name}</p>
                    <p><strong>Status:</strong> {severity}</p>
                </div>
                """, unsafe_allow_html=True)
            elif "POTENTIAL" in severity:
                st.markdown(f"""
                <div class="conflict-potential">
                    <h2>🟡 POTENTIAL CONFLICT DETECTED</h2>
                    <p><strong>Search Name:</strong> {search_name}</p>
                    <p><strong>Status:</strong> {severity}</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="conflict-clear">
                    <h2>✅ NO CONFLICT FOUND</h2>
                    <p><strong>Search Name:</strong> {search_name}</p>
                    <p><strong>Status:</strong> Clear to proceed</p>
                </div>
                """, unsafe_allow_html=True)
            
            # Recommendation
            st.markdown("### 📋 Recommendation")
            st.info(result.get_recommendation())
            
            # Conflict details
            if result.absolute_conflicts:
                st.markdown("### 🔴 Absolute Conflicts")
                for i, conflict in enumerate(result.absolute_conflicts, 1):
                    with st.expander(f"{i}. {conflict['matched_name']} ({conflict['similarity']}% match)"):
                        st.markdown(f"**Type:** {conflict['type']}")
                        st.markdown(f"**Similarity Score:** {conflict['similarity']}%")
                        st.markdown(f"**Details:** {conflict['details']}")
            
            if result.potential_conflicts:
                st.markdown("### 🟡 Potential Conflicts")
                for i, conflict in enumerate(result.potential_conflicts, 1):
                    with st.expander(f"{i}. {conflict['matched_name']} ({conflict['similarity']}% match)"):
                        st.markdown(f"**Type:** {conflict['type']}")
                        st.markdown(f"**Similarity Score:** {conflict['similarity']}%")
                        st.markdown(f"**Details:** {conflict['details']}")
            
            # Export report
            st.markdown("---")
            col1, col2, col3 = st.columns([1, 1, 2])
            
            with col1:
                # Generate report text for download
                from conflict_checker import generate_report_text
                report_text = generate_report_text(result)
                
                st.download_button(
                    label="📥 Download Report",
                    data=report_text,
                    file_name=f"conflict_report_{search_name.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                    mime="text/plain",
                    use_container_width=True
                )
            
            with col2:
                if st.button("🔄 New Search", use_container_width=True):
                    st.rerun()
    
    # Search history
    if st.session_state.search_history:
        st.markdown("---")
        st.markdown("### 📜 Recent Searches")
        
        # Create expandable section for history
        with st.expander("View Search History", expanded=False):
            for i, search in enumerate(st.session_state.search_history[:10], 1):
                severity_icon = "🔴" if "ABSOLUTE" in search['severity'] else "🟡" if "POTENTIAL" in search['severity'] else "✅"
                st.text(f"{severity_icon} {search['name']} - {search['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}")
        
        # Download search history
        if len(st.session_state.search_history) > 0:
            history_text = "CONFLICT CHECK SEARCH HISTORY\n"
            history_text += "=" * 70 + "\n\n"
            for search in st.session_state.search_history:
                history_text += f"Name: {search['name']}\n"
                history_text += f"Timestamp: {search['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}\n"
                history_text += f"Result: {search['severity']}\n"
                history_text += "-" * 70 + "\n"
            
            st.download_button(
                label="📥 Download Search History",
                data=history_text,
                file_name=f"search_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                mime="text/plain",
                use_container_width=True
            )

elif page == "👥 Clients":
    st.markdown('<div class="main-header">👥 Client Management</div>', unsafe_allow_html=True)
    st.markdown("View and manage your client database")
    st.markdown("---")
    
    # Add new client section
    with st.expander("➕ Add New Client", expanded=False):
        st.markdown("### Add New Client")
        
        with st.form("add_client_form"):
            client_name = st.text_input(
                "Client Name *",
                placeholder="e.g., Pedro Gonzales or Tech Solutions Inc"
            )
            
            col1, col2 = st.columns(2)
            
            with col1:
                client_type = st.selectbox(
                    "Client Type *",
                    ["Individual", "Corporation"]
                )
            
            with col2:
                client_status = st.selectbox(
                    "Status",
                    ["Active", "Inactive"]
                )
            
            aliases = st.text_area(
                "Aliases (comma-separated)",
                placeholder="e.g., Pete Gonzales, Pedro G., P. Gonzales",
                help="Enter alternative names or variations separated by commas"
            )
            
            submitted = st.form_submit_button("➕ Add Client", type="primary", use_container_width=True)
            
            if submitted:
                if client_name:
                    try:
                        client_id = add_client(client_name, client_type, aliases, client_status)
                        st.success(f"✅ Client '{client_name}' added successfully! (ID: {client_id})")
                        st.balloons()
                    except Exception as e:
                        st.error(f"❌ Error adding client: {str(e)}")
                else:
                    st.error("❌ Please enter a client name")
    
    st.markdown("---")
    st.markdown("### 📋 All Clients")
    
    # View clients section
    
    # View clients section
    clients = get_all_clients()
    
    if clients:
        # Convert to DataFrame
        df = pd.DataFrame(clients, columns=[
            'ID', 'Name', 'Type', 'Aliases', 'Status', 'Date Added'
        ])
        
        # Filters
        col1, col2 = st.columns(2)
        with col1:
            filter_type = st.selectbox("Filter by Type", ["All", "Individual", "Corporation"])
        with col2:
            filter_status = st.selectbox("Filter by Status", ["All", "Active", "Inactive"])
        
        # Apply filters
        filtered_df = df.copy()
        if filter_type != "All":
            filtered_df = filtered_df[filtered_df['Type'] == filter_type]
        if filter_status != "All":
            filtered_df = filtered_df[filtered_df['Status'] == filter_status]
        
        st.markdown(f"**Showing {len(filtered_df)} of {len(clients)} clients**")
        st.dataframe(filtered_df, use_container_width=True, hide_index=True)
    else:
        st.info("No clients found. Initialize demo data in Settings.")

elif page == "📁 Matters":
    st.markdown('<div class="main-header">📁 Matter Management</div>', unsafe_allow_html=True)
    st.markdown("View and manage legal matters")
    st.markdown("---")
    
    # Add new matter section
    with st.expander("➕ Add New Matter", expanded=False):
        st.markdown("### Add New Matter")
        
        # Get clients for dropdown
        clients = get_all_clients()
        
        if not clients:
            st.warning("⚠️ No clients available. Please add clients first!")
        else:
            with st.form("add_matter_form"):
                # Create client options
                client_options = {f"{c[1]} (ID: {c[0]})": c[0] for c in clients}
                
                selected_client = st.selectbox(
                    "Select Client *",
                    options=list(client_options.keys())
                )
                
                matter_title = st.text_input(
                    "Matter Title *",
                    placeholder="e.g., Contract Dispute - Software Development Agreement"
                )
                
                opposing_party = st.text_input(
                    "Opposing Party",
                    placeholder="e.g., XYZ Corporation (optional)"
                )
                
                col1, col2 = st.columns(2)
                
                with col1:
                    matter_type = st.selectbox(
                        "Matter Type *",
                        ["Litigation", "Corporate", "Property", "Family", "Employment"]
                    )
                
                with col2:
                    matter_status = st.selectbox(
                        "Status",
                        ["Active", "Closed"]
                    )
                
                col3, col4 = st.columns(2)
                
                with col3:
                    date_opened = st.date_input(
                        "Date Opened",
                        value=datetime.now()
                    )
                
                with col4:
                    date_closed = st.date_input(
                        "Date Closed (if applicable)",
                        value=None
                    )
                
                submitted = st.form_submit_button("➕ Add Matter", type="primary", use_container_width=True)
                
                if submitted:
                    if matter_title and selected_client:
                        try:
                            client_id = client_options[selected_client]
                            date_opened_str = date_opened.strftime('%Y-%m-%d')
                            date_closed_str = date_closed.strftime('%Y-%m-%d') if date_closed else None
                            
                            matter_id = add_matter(
                                client_id,
                                matter_title,
                                opposing_party,
                                matter_type,
                                matter_status,
                                date_opened_str,
                                date_closed_str
                            )
                            st.success(f"✅ Matter '{matter_title}' added successfully! (ID: {matter_id})")
                            st.balloons()
                        except Exception as e:
                            st.error(f"❌ Error adding matter: {str(e)}")
                    else:
                        st.error("❌ Please fill in all required fields")
    
    st.markdown("---")
    st.markdown("### 📋 All Matters")
    
    # View matters section
    
    # View matters section
    matters = get_matters_with_client_info()
    
    if matters:
        df = pd.DataFrame(matters, columns=[
            'Matter ID', 'Matter Title', 'Client', 'Opposing Party', 
            'Type', 'Status', 'Date Opened', 'Date Closed'
        ])
        
        # Filters
        col1, col2 = st.columns(2)
        with col1:
            filter_type = st.selectbox("Filter by Type", 
                ["All", "Litigation", "Corporate", "Property", "Family", "Employment"])
        with col2:
            filter_status = st.selectbox("Filter by Status", ["All", "Active", "Closed"])
        
        # Apply filters
        filtered_df = df.copy()
        if filter_type != "All":
            filtered_df = filtered_df[filtered_df['Type'] == filter_type]
        if filter_status != "All":
            filtered_df = filtered_df[filtered_df['Status'] == filter_status]
        
        st.markdown(f"**Showing {len(filtered_df)} of {len(matters)} matters**")
        st.dataframe(filtered_df, use_container_width=True, hide_index=True)
    else:
        st.info("No matters found. Initialize demo data in Settings.")

elif page == "⚙️ Settings":
    st.markdown('<div class="main-header">⚙️ Settings & Demo Management</div>', unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("### 🗄️ Database Management")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Reset Demo Data")
        st.markdown("Clear all data and repopulate with sample clients and matters.")
        if st.button("🔄 Reset & Repopulate", type="primary", use_container_width=True):
            with st.spinner("Resetting database..."):
                populate_demo_data()
                st.success("✅ Demo data reset successfully!")
                st.rerun()
    
    with col2:
        st.markdown("#### Clear Search History")
        st.markdown("Remove all conflict check search history from this session.")
        if st.button("🗑️ Clear History", use_container_width=True):
            st.session_state.search_history = []
            st.success("✅ Search history cleared!")
    
    st.markdown("---")
    
    # About section
    st.markdown("### ℹ️ About ConflictCheck Demo")
    st.markdown("""
    **Version:** 1.0 (Proof of Concept)
    
    **Features:**
    - Automated conflict of interest detection
    - Fuzzy name matching optimized for Filipino names
    - Corporate entity alias recognition
    - Opposing party conflict checks
    - Severity classification (Absolute/Potential/None)
    - Exportable conflict reports
    
    **Technology Stack:**
    - Streamlit (Web Interface)
    - SQLite (Database)
    - FuzzyWuzzy (Name Matching)
    - Python 3.x
    
    **Target Audience:**
    Small to medium law firms in the Philippines
    """)