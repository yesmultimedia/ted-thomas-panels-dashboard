import json

# Read the JSON data
with open('/home/ubuntu/panel_data.json', 'r') as f:
    data = json.load(f)

# Convert to JSON string for embedding
data_json = json.dumps(data)

# Create the HTML with embedded data
html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ted Thomas Panels - Interactive Dashboard</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }}

        .container {{
            max-width: 1400px;
            margin: 0 auto;
        }}

        .header {{
            background: white;
            padding: 30px;
            border-radius: 12px;
            margin-bottom: 30px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
        }}

        .header h1 {{
            color: #2c3e50;
            margin-bottom: 10px;
            font-size: 32px;
        }}

        .header p {{
            color: #7f8c8d;
            margin: 5px 0;
            font-size: 14px;
        }}

        .controls-section {{
            background: white;
            padding: 25px;
            border-radius: 12px;
            margin-bottom: 30px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
        }}

        .controls-title {{
            font-size: 18px;
            font-weight: 600;
            color: #2c3e50;
            margin-bottom: 20px;
            display: flex;
            align-items: center;
            gap: 10px;
        }}

        .controls-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 20px;
        }}

        .control-group {{
            display: flex;
            flex-direction: column;
        }}

        .control-group label {{
            font-weight: 600;
            color: #34495e;
            margin-bottom: 8px;
            font-size: 13px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}

        .control-group input,
        .control-group select {{
            padding: 10px 12px;
            border: 2px solid #ecf0f1;
            border-radius: 6px;
            font-size: 14px;
            transition: all 0.3s ease;
            font-family: inherit;
        }}

        .control-group input:focus,
        .control-group select:focus {{
            outline: none;
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }}

        .button-group {{
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
        }}

        .btn {{
            padding: 10px 20px;
            border: none;
            border-radius: 6px;
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}

        .btn-primary {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }}

        .btn-primary:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
        }}

        .btn-secondary {{
            background: #ecf0f1;
            color: #34495e;
        }}

        .btn-secondary:hover {{
            background: #d5dbdb;
        }}

        .stats {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 15px;
            margin-top: 20px;
            padding-top: 20px;
            border-top: 2px solid #ecf0f1;
        }}

        .stat-box {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px;
            border-radius: 8px;
            text-align: center;
        }}

        .stat-label {{
            font-size: 12px;
            opacity: 0.9;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}

        .stat-value {{
            font-size: 24px;
            font-weight: bold;
            margin-top: 5px;
        }}

        .panels-container {{
            display: grid;
            gap: 30px;
        }}

        .panel-card {{
            background: white;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
            transition: all 0.3s ease;
        }}

        .panel-card:hover {{
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.15);
            transform: translateY(-2px);
        }}

        .panel-header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}

        .panel-header h2 {{
            font-size: 20px;
            margin: 0;
        }}

        .panel-meta {{
            display: flex;
            gap: 15px;
            flex-wrap: wrap;
            margin-top: 10px;
            font-size: 13px;
            opacity: 0.9;
        }}

        .panel-content {{
            padding: 20px;
        }}

        .panel-description {{
            background: #f8f9fa;
            padding: 15px;
            border-radius: 6px;
            margin-bottom: 20px;
            font-size: 14px;
            line-height: 1.6;
            color: #555;
        }}

        .table-wrapper {{
            overflow-x: auto;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 13px;
        }}

        thead {{
            background: #f8f9fa;
            border-bottom: 2px solid #ecf0f1;
        }}

        th {{
            padding: 12px;
            text-align: left;
            font-weight: 600;
            color: #34495e;
            cursor: pointer;
            user-select: none;
            white-space: nowrap;
            position: relative;
        }}

        th:hover {{
            background: #ecf0f1;
        }}

        th.sortable::after {{
            content: ' ⇅';
            opacity: 0.4;
            font-size: 12px;
        }}

        th.sorted-asc::after {{
            content: ' ↑';
            opacity: 1;
            color: #667eea;
        }}

        th.sorted-desc::after {{
            content: ' ↓';
            opacity: 1;
            color: #667eea;
        }}

        td {{
            padding: 12px;
            border-bottom: 1px solid #ecf0f1;
        }}

        tbody tr:hover {{
            background: #f8f9fa;
        }}

        tbody tr:nth-child(even) {{
            background: #fafbfc;
        }}

        .badge {{
            display: inline-block;
            padding: 4px 10px;
            border-radius: 12px;
            font-size: 12px;
            font-weight: 600;
            white-space: nowrap;
        }}

        .badge-awareness {{
            background: #d4edda;
            color: #155724;
        }}

        .badge-awareness.product_aware {{
            background: #fff3cd;
            color: #856404;
        }}

        .badge-awareness.problem_aware {{
            background: #f8d7da;
            color: #721c24;
        }}

        .badge-awareness.solution_aware {{
            background: #cfe2ff;
            color: #084298;
        }}

        .badge-awareness.unaware {{
            background: #e2e3e5;
            color: #383d41;
        }}

        .badge-weight {{
            background: #cfe2ff;
            color: #084298;
        }}

        .no-results {{
            text-align: center;
            padding: 40px;
            color: #7f8c8d;
        }}

        .no-results-icon {{
            font-size: 48px;
            margin-bottom: 15px;
            opacity: 0.5;
        }}

        .toggle-btn {{
            background: #ecf0f1;
            color: #34495e;
            padding: 8px 12px;
            border-radius: 4px;
            font-size: 12px;
            cursor: pointer;
            border: none;
            transition: all 0.3s ease;
        }}

        .toggle-btn:hover {{
            background: #d5dbdb;
        }}

        .toggle-btn.collapsed::before {{
            content: '▶ ';
        }}

        .toggle-btn.expanded::before {{
            content: '▼ ';
        }}

        .personas-table {{
            display: none;
        }}

        .personas-table.visible {{
            display: table;
        }}

        @media (max-width: 768px) {{
            .controls-grid {{
                grid-template-columns: 1fr;
            }}

            .header h1 {{
                font-size: 24px;
            }}

            .panel-header {{
                flex-direction: column;
                align-items: flex-start;
            }}

            .stats {{
                grid-template-columns: repeat(2, 1fr);
            }}

            table {{
                font-size: 12px;
            }}

            th, td {{
                padding: 8px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🎯 Ted Thomas Panels Dashboard</h1>
            <p><strong>Brand:</strong> Ted Thomas (tedthomas.com) — real estate & tax lien investing education</p>
            <p><strong>Generated:</strong> March 12, 2026</p>
            <p><strong>Data:</strong> 8 panels with 96 personas across multiple customer segments</p>
        </div>

        <div class="controls-section">
            <div class="controls-title">🔍 Filter & Search</div>
            
            <div class="controls-grid">
                <div class="control-group">
                    <label for="search-name">Search by Name</label>
                    <input type="text" id="search-name" placeholder="e.g., Robert Chambers">
                </div>

                <div class="control-group">
                    <label for="filter-panel">Filter by Panel</label>
                    <select id="filter-panel">
                        <option value="">All Panels</option>
                    </select>
                </div>

                <div class="control-group">
                    <label for="filter-awareness">Filter by Awareness Level</label>
                    <select id="filter-awareness">
                        <option value="">All Levels</option>
                        <option value="most_aware">Most Aware</option>
                        <option value="product_aware">Product Aware</option>
                        <option value="problem_aware">Problem Aware</option>
                        <option value="solution_aware">Solution Aware</option>
                        <option value="unaware">Unaware</option>
                    </select>
                </div>

                <div class="control-group">
                    <label for="filter-skepticism">Filter by Skepticism</label>
                    <select id="filter-skepticism">
                        <option value="">All Levels</option>
                        <option value="Low">Low</option>
                        <option value="Medium">Medium</option>
                        <option value="High">High</option>
                        <option value="Very_High">Very High</option>
                    </select>
                </div>

                <div class="control-group">
                    <label for="filter-location">Filter by Location (State)</label>
                    <input type="text" id="filter-location" placeholder="e.g., CA, FL, TX">
                </div>

                <div class="control-group">
                    <label for="filter-age-min">Age Range (Min)</label>
                    <input type="number" id="filter-age-min" placeholder="Min age" min="0" max="100">
                </div>

                <div class="control-group">
                    <label for="filter-age-max">Age Range (Max)</label>
                    <input type="number" id="filter-age-max" placeholder="Max age" min="0" max="100">
                </div>

                <div class="control-group">
                    <label for="filter-income-min">Income Range (Min)</label>
                    <input type="text" id="filter-income-min" placeholder="e.g., 50000">
                </div>
            </div>

            <div class="button-group">
                <button class="btn btn-primary" onclick="applyFilters()">Apply Filters</button>
                <button class="btn btn-secondary" onclick="resetFilters()">Reset All</button>
            </div>

            <div class="stats">
                <div class="stat-box">
                    <div class="stat-label">Total Personas</div>
                    <div class="stat-value" id="stat-total">96</div>
                </div>
                <div class="stat-box">
                    <div class="stat-label">Panels</div>
                    <div class="stat-value" id="stat-panels">8</div>
                </div>
                <div class="stat-box">
                    <div class="stat-label">Visible Results</div>
                    <div class="stat-value" id="stat-visible">96</div>
                </div>
                <div class="stat-box">
                    <div class="stat-label">Most Aware</div>
                    <div class="stat-value" id="stat-aware">-</div>
                </div>
            </div>
        </div>

        <div class="panels-container" id="panels-container">
            <!-- Panels will be inserted here -->
        </div>
    </div>

    <script>
        let allData = {data_json};
        let filteredData = null;

        // Initialize app
        function initializeApp() {{
            filteredData = JSON.parse(JSON.stringify(allData));
            
            populatePanelFilter();
            renderPanels();
            updateStats();
        }}

        function populatePanelFilter() {{
            const select = document.getElementById('filter-panel');
            const panels = allData.panels || [];
            
            panels.forEach(panel => {{
                const option = document.createElement('option');
                option.value = panel.id;
                option.textContent = panel.panel_name;
                select.appendChild(option);
            }});
        }}

        function applyFilters() {{
            const searchName = document.getElementById('search-name').value.toLowerCase();
            const panelFilter = document.getElementById('filter-panel').value;
            const awarenessFilter = document.getElementById('filter-awareness').value;
            const skepticismFilter = document.getElementById('filter-skepticism').value;
            const locationFilter = document.getElementById('filter-location').value.toUpperCase();
            const ageMin = parseInt(document.getElementById('filter-age-min').value) || 0;
            const ageMax = parseInt(document.getElementById('filter-age-max').value) || 150;
            const incomeMin = parseInt(document.getElementById('filter-income-min').value) || 0;

            filteredData = JSON.parse(JSON.stringify(allData));

            // Filter panels
            if (panelFilter) {{
                filteredData.panels = filteredData.panels.filter(p => p.id === panelFilter);
            }}

            // Filter personas within each panel
            filteredData.panels.forEach(panel => {{
                panel.personas = panel.personas.filter(persona => {{
                    const matchesName = persona.name.toLowerCase().includes(searchName);
                    const matchesAwareness = !awarenessFilter || persona.awareness_level === awarenessFilter;
                    const matchesSkepticism = !skepticismFilter || persona.skepticism === skepticismFilter;
                    
                    const location = persona.location.split(',')[1]?.trim().toUpperCase() || '';
                    const matchesLocation = !locationFilter || location.includes(locationFilter);
                    
                    const matchesAge = persona.age >= ageMin && persona.age <= ageMax;
                    
                    const incomeValue = parseInt(persona.income_level.replace(/[^\\d]/g, '')) || 0;
                    const matchesIncome = incomeValue >= incomeMin;

                    return matchesName && matchesAwareness && matchesSkepticism && 
                           matchesLocation && matchesAge && matchesIncome;
                }});
            }});

            renderPanels();
            updateStats();
        }}

        function resetFilters() {{
            document.getElementById('search-name').value = '';
            document.getElementById('filter-panel').value = '';
            document.getElementById('filter-awareness').value = '';
            document.getElementById('filter-skepticism').value = '';
            document.getElementById('filter-location').value = '';
            document.getElementById('filter-age-min').value = '';
            document.getElementById('filter-age-max').value = '';
            document.getElementById('filter-income-min').value = '';

            filteredData = JSON.parse(JSON.stringify(allData));
            renderPanels();
            updateStats();
        }}

        function renderPanels() {{
            const container = document.getElementById('panels-container');
            container.innerHTML = '';

            const panels = filteredData.panels || [];

            if (panels.length === 0) {{
                container.innerHTML = '<div class="no-results"><div class="no-results-icon">🔍</div><p>No panels match your filters.</p></div>';
                return;
            }}

            panels.forEach((panel, panelIndex) => {{
                const panelCard = document.createElement('div');
                panelCard.className = 'panel-card';

                const personas = panel.personas || [];
                const visibleCount = personas.length;

                const panelHeaderHTML = `
                    <div class="panel-header">
                        <div>
                            <h2>${{escapeHtml(panel.panel_name)}}</h2>
                            <div class="panel-meta">
                                <span>📊 ${{visibleCount}} persona${{visibleCount !== 1 ? 's' : ''}}</span>
                                <span>📁 ${{panel.source_records.toLocaleString()}} records</span>
                                <span>🏷️ ${{escapeHtml(panel.vertical)}}</span>
                            </div>
                        </div>
                        <button class="toggle-btn expanded" onclick="togglePanel(event)">Hide</button>
                    </div>
                `;

                let tableHTML = `
                    <div class="panel-content">
                        <div class="panel-description">
                            <strong>Description:</strong> ${{escapeHtml(panel.description)}}
                        </div>
                        <div class="table-wrapper">
                            <table class="personas-table visible">
                                <thead>
                                    <tr>
                                        <th class="sortable" onclick="sortTable(event)">Name</th>
                                        <th class="sortable" onclick="sortTable(event)">Age</th>
                                        <th class="sortable" onclick="sortTable(event)">Gender</th>
                                        <th class="sortable" onclick="sortTable(event)">Location</th>
                                        <th class="sortable" onclick="sortTable(event)">Income</th>
                                        <th class="sortable" onclick="sortTable(event)">Awareness</th>
                                        <th class="sortable" onclick="sortTable(event)">Urgency</th>
                                        <th class="sortable" onclick="sortTable(event)">Skepticism</th>
                                        <th class="sortable" onclick="sortTable(event)">Weight</th>
                                    </tr>
                                </thead>
                                <tbody>
                `;

                if (personas.length === 0) {{
                    tableHTML += `
                        <tr>
                            <td colspan="9" style="text-align: center; padding: 30px; color: #7f8c8d;">
                                No personas match your filters
                            </td>
                        </tr>
                    `;
                }} else {{
                    personas.forEach(persona => {{
                        const awarenessClass = `badge-awareness ${{persona.awareness_level}}`;
                        const awarenessLabel = persona.awareness_level.replace(/_/g, ' ').replace(/\\b\\w/g, l => l.toUpperCase());
                        
                        tableHTML += `
                            <tr>
                                <td><strong>${{escapeHtml(persona.name)}}</strong></td>
                                <td>${{persona.age}}</td>
                                <td>${{escapeHtml(persona.gender)}}</td>
                                <td>${{escapeHtml(persona.location)}}</td>
                                <td>${{escapeHtml(persona.income_level)}}</td>
                                <td><span class="badge ${{awarenessClass}}">${{awarenessLabel}}</span></td>
                                <td>${{escapeHtml(persona.urgency)}}</td>
                                <td>${{escapeHtml(persona.skepticism)}}</td>
                                <td><span class="badge badge-weight">${{persona.weight}}</span></td>
                            </tr>
                        `;
                    }});
                }}

                tableHTML += `
                                </tbody>
                            </table>
                        </div>
                    </div>
                `;

                panelCard.innerHTML = panelHeaderHTML + tableHTML;
                container.appendChild(panelCard);
            }});
        }}

        function togglePanel(event) {{
            const btn = event.target;
            const panelCard = btn.closest('.panel-card');
            const table = panelCard.querySelector('.personas-table');
            
            table.classList.toggle('visible');
            btn.classList.toggle('expanded');
            btn.classList.toggle('collapsed');
            btn.textContent = table.classList.contains('visible') ? 'Hide' : 'Show';
        }}

        function sortTable(event) {{
            const header = event.target;
            const table = header.closest('table');
            const tbody = table.querySelector('tbody');
            const rows = Array.from(tbody.querySelectorAll('tr'));
            const columnIndex = Array.from(header.parentNode.children).indexOf(header);

            // Remove all sort indicators
            table.querySelectorAll('th').forEach(th => {{
                th.classList.remove('sorted-asc', 'sorted-desc');
            }});

            const isAscending = !header.classList.contains('sorted-asc');

            rows.sort((a, b) => {{
                const aValue = a.children[columnIndex].textContent.trim();
                const bValue = b.children[columnIndex].textContent.trim();

                let aNum = parseFloat(aValue) || aValue.toLowerCase();
                let bNum = parseFloat(bValue) || bValue.toLowerCase();

                if (isAscending) {{
                    return aNum > bNum ? 1 : -1;
                }} else {{
                    return aNum < bNum ? 1 : -1;
                }}
            }});

            rows.forEach(row => tbody.appendChild(row));

            header.classList.add(isAscending ? 'sorted-asc' : 'sorted-desc');
        }}

        function updateStats() {{
            const totalPersonas = allData.panels.reduce((sum, p) => sum + p.personas.length, 0);
            const visiblePersonas = filteredData.panels.reduce((sum, p) => sum + p.personas.length, 0);
            const visiblePanels = filteredData.panels.length;
            
            const mostAwareCount = filteredData.panels.reduce((sum, p) => {{
                return sum + p.personas.filter(per => per.awareness_level === 'most_aware').length;
            }}, 0);

            document.getElementById('stat-total').textContent = totalPersonas;
            document.getElementById('stat-panels').textContent = allData.panels.length;
            document.getElementById('stat-visible').textContent = visiblePersonas;
            document.getElementById('stat-aware').textContent = mostAwareCount;
        }}

        function escapeHtml(text) {{
            const div = document.createElement('div');
            div.textContent = text;
            return div.innerHTML;
        }}

        // Initialize on page load
        document.addEventListener('DOMContentLoaded', initializeApp);
    </script>
</body>
</html>
"""

# Save to file
with open('/home/ubuntu/interactive_panels_fixed.html', 'w') as f:
    f.write(html_content)

print("✅ Fixed interactive dashboard created: /home/ubuntu/interactive_panels_fixed.html")
print(f"   File size: {len(html_content) / 1024:.1f} KB")
print("   Data embedded: Yes (standalone file)")
