import json
import html

# Read and parse JSON
with open('/home/ubuntu/upload/pasted_content.txt', 'r') as f:
    content = f.read()

json_start = content.find('{')
json_end = content.rfind('}') + 1
json_content = content[json_start:json_end]
data = json.loads(json_content)

# Create HTML document
html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ted Thomas Panels - Data Visualization</title>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
            margin: 20px;
            background-color: #f5f5f5;
            color: #333;
        }
        .header {
            background-color: #2c3e50;
            color: white;
            padding: 20px;
            border-radius: 8px;
            margin-bottom: 30px;
        }
        .header h1 {
            margin: 0 0 10px 0;
            font-size: 28px;
        }
        .header p {
            margin: 5px 0;
            font-size: 14px;
            opacity: 0.9;
        }
        .panel-section {
            background-color: white;
            margin-bottom: 30px;
            border-radius: 8px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            overflow: hidden;
        }
        .panel-header {
            background-color: #34495e;
            color: white;
            padding: 15px 20px;
            border-bottom: 3px solid #3498db;
        }
        .panel-header h2 {
            margin: 0;
            font-size: 20px;
        }
        .panel-info {
            padding: 15px 20px;
            background-color: #ecf0f1;
            border-bottom: 1px solid #bdc3c7;
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
        }
        .info-item {
            font-size: 13px;
        }
        .info-label {
            font-weight: bold;
            color: #2c3e50;
            margin-bottom: 3px;
        }
        .info-value {
            color: #555;
        }
        .panel-description {
            padding: 15px 20px;
            background-color: #f9f9f9;
            border-bottom: 1px solid #e0e0e0;
            font-size: 14px;
            line-height: 1.6;
        }
        table {
            width: 100%;
            border-collapse: collapse;
        }
        th {
            background-color: #3498db;
            color: white;
            padding: 12px;
            text-align: left;
            font-weight: 600;
            font-size: 13px;
            border-bottom: 2px solid #2980b9;
        }
        td {
            padding: 12px;
            border-bottom: 1px solid #e0e0e0;
            font-size: 13px;
        }
        tr:hover {
            background-color: #f5f5f5;
        }
        tr:nth-child(even) {
            background-color: #fafafa;
        }
        .weight-badge {
            display: inline-block;
            background-color: #3498db;
            color: white;
            padding: 3px 8px;
            border-radius: 12px;
            font-weight: bold;
            font-size: 12px;
        }
        .awareness-badge {
            display: inline-block;
            padding: 3px 8px;
            border-radius: 4px;
            font-size: 12px;
            font-weight: 500;
        }
        .awareness-most_aware {
            background-color: #d4edda;
            color: #155724;
        }
        .awareness-product_aware {
            background-color: #fff3cd;
            color: #856404;
        }
        .awareness-problem_aware {
            background-color: #f8d7da;
            color: #721c24;
        }
        .source-files {
            font-size: 12px;
            color: #666;
            margin-top: 10px;
        }
        .source-files strong {
            display: block;
            margin-bottom: 5px;
        }
        .source-files ul {
            margin: 5px 0;
            padding-left: 20px;
        }
        .source-files li {
            margin: 3px 0;
        }
    </style>
</head>
<body>
"""

# Add header
brand = html.escape(data.get('brand', ''))
generated = data.get('generated', '')
note = html.escape(data.get('note', ''))

html_content += f"""    <div class="header">
        <h1>Ted Thomas Panels Data</h1>
        <p><strong>Brand:</strong> {brand}</p>
        <p><strong>Generated:</strong> {generated}</p>
        <p><strong>Note:</strong> {note}</p>
    </div>
"""

# Add panel sections
for panel in data.get('panels', []):
    panel_id = html.escape(panel.get('id', ''))
    panel_name = html.escape(panel.get('panel_name', ''))
    description = html.escape(panel.get('description', ''))
    source_records = panel.get('source_records', 0)
    vertical = html.escape(panel.get('vertical', ''))
    conversion_type = html.escape(panel.get('conversion_type', ''))
    source_files = panel.get('source_files', [])
    personas = panel.get('personas', [])
    
    html_content += f"""
    <div class="panel-section">
        <div class="panel-header">
            <h2>{panel_name}</h2>
        </div>
        <div class="panel-info">
            <div class="info-item">
                <div class="info-label">Panel ID</div>
                <div class="info-value">{panel_id}</div>
            </div>
            <div class="info-item">
                <div class="info-label">Total Records</div>
                <div class="info-value">{source_records:,}</div>
            </div>
            <div class="info-item">
                <div class="info-label">Vertical</div>
                <div class="info-value">{vertical}</div>
            </div>
            <div class="info-item">
                <div class="info-label">Conversion Type</div>
                <div class="info-value">{conversion_type}</div>
            </div>
            <div class="info-item">
                <div class="info-label">Personas</div>
                <div class="info-value">{len(personas)}</div>
            </div>
        </div>
        <div class="panel-description">
            <strong>Description:</strong> {description}
        </div>
        <table>
            <thead>
                <tr>
                    <th>Name</th>
                    <th>Age</th>
                    <th>Gender</th>
                    <th>Location</th>
                    <th>Income</th>
                    <th>Awareness</th>
                    <th>Urgency</th>
                    <th>Skepticism</th>
                    <th>Weight</th>
                </tr>
            </thead>
            <tbody>
"""
    
    for persona in personas:
        name = html.escape(persona.get('name', ''))
        age = persona.get('age', '')
        gender = html.escape(persona.get('gender', ''))
        location = html.escape(persona.get('location', ''))
        income = html.escape(persona.get('income_level', ''))
        awareness = persona.get('awareness_level', '')
        urgency = html.escape(persona.get('urgency', ''))
        skepticism = html.escape(persona.get('skepticism', ''))
        weight = persona.get('weight', '')
        
        awareness_class = f"awareness-{awareness}"
        awareness_display = awareness.replace('_', ' ').title()
        
        html_content += f"""                <tr>
                    <td><strong>{name}</strong></td>
                    <td>{age}</td>
                    <td>{gender.title()}</td>
                    <td>{location}</td>
                    <td>{income}</td>
                    <td><span class="awareness-badge {awareness_class}">{awareness_display}</span></td>
                    <td>{urgency}</td>
                    <td>{skepticism.title()}</td>
                    <td><span class="weight-badge">{weight}</span></td>
                </tr>
"""
    
    html_content += """            </tbody>
        </table>
        <div class="source-files">
            <strong>Source Files:</strong>
            <ul>
"""
    
    for source_file in source_files:
        html_content += f"                <li>{html.escape(source_file)}</li>\n"
    
    html_content += """            </ul>
        </div>
    </div>
"""

html_content += """
</body>
</html>
"""

# Save to file
with open('/home/ubuntu/ted_thomas_panels.html', 'w') as f:
    f.write(html_content)

print("HTML file created successfully: /home/ubuntu/ted_thomas_panels.html")
