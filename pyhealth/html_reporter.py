# def generate_html(results, filename):
#
#     if not results:
#         project_score = 0
#     else:
#         project_score = round(
#             sum(
#                 package["health_score"]
#                 for package in results
#             ) / len(results)
#         )
#
#     html = f"""
#     <!DOCTYPE html>
#     <html>
#     <head>
#         <title>PyHealth Report</title>
#
#         <style>
#
#             body {{
#                 font-family: Arial, sans-serif;
#                 background-color: #f4f6f9;
#                 padding: 40px;
#                 margin: 0;
#             }}
#
#             .container {{
#                 max-width: 1200px;
#                 margin: auto;
#             }}
#
#             h1 {{
#                 text-align: center;
#                 color: #2c3e50;
#             }}
#
#             .score-card {{
#                 background: white;
#                 border-radius: 12px;
#                 padding: 25px;
#                 text-align: center;
#                 margin: 30px 0;
#                 box-shadow: 0 2px 10px rgba(0,0,0,0.1);
#             }}
#
#             .score {{
#                 font-size: 48px;
#                 font-weight: bold;
#                 color: #27ae60;
#             }}
#
#             .score-label {{
#                 color: #666;
#                 font-size: 18px;
#             }}
#
#             table {{
#                 width: 100%;
#                 border-collapse: collapse;
#                 background: white;
#                 box-shadow: 0 2px 10px rgba(0,0,0,0.1);
#             }}
#
#             th {{
#                 background: #2c3e50;
#                 color: white;
#                 padding: 14px;
#             }}
#
#             td {{
#                 padding: 12px;
#                 text-align: center;
#                 border-bottom: 1px solid #ddd;
#             }}
#
#             tr:hover {{
#                 background: #f8f9fa;
#             }}
#
#             .healthy {{
#                 color: green;
#                 font-weight: bold;
#             }}
#
#             .warning {{
#                 color: orange;
#                 font-weight: bold;
#             }}
#
#             .danger {{
#                 color: red;
#                 font-weight: bold;
#             }}
#
#         </style>
#     </head>
#
#     <body>
#
#         <div class="container">
#
#             <h1>PyHealth Report</h1>
#
#             <div class="score-card">
#                 <div class="score">{project_score}/100</div>
#                 <div class="score-label">
#                     Project Health Score
#                 </div>
#             </div>
#
#             <table>
#
#                 <tr>
#                     <th>Package</th>
#                     <th>Current Version</th>
#                     <th>Latest Version</th>
#                     <th>Status</th>
#                     <th>Vulnerabilities</th>
#                     <th>Stars</th>
#                     <th>Activity</th>
#                     <th>Health</th>
#                 </tr>
#     """
#
#     for package in results:
#
#         health_class = "healthy"
#
#         if package["health_score"] < 80:
#             health_class = "warning"
#
#         if package["health_score"] < 60:
#             health_class = "danger"
#
#         html += f"""
#             <tr>
#                 <td>{package['name']}</td>
#                 <td>{package['current_version']}</td>
#                 <td>{package['latest_version']}</td>
#                 <td>{package['status']}</td>
#                 <td>{package['vulnerability_count']}</td>
#                 <td>{package['stars']}</td>
#                 <td>{package['activity']}</td>
#                 <td class="{health_class}">
#                     {package['health_score']}
#                 </td>
#             </tr>
#         """
#
#     html += """
#             </table>
#
#         </div>
#
#     </body>
#     </html>
#     """
#
#     with open(filename, "w", encoding="utf-8") as file:
#         file.write(html)
#
#     print(f"HTML report generated: {filename}")
#
#


from datetime import datetime


def generate_html(results, filename):

    if not results:
        project_score = 0
    else:
        project_score = round(
            sum(
                package["health_score"]
                for package in results
            ) / len(results)
        )

    if project_score >= 80:
        score_color = "#22c55e"
        score_label = "Healthy"
    elif project_score >= 60:
        score_color = "#f59e0b"
        score_label = "Needs Attention"
    else:
        score_color = "#ef4444"
        score_label = "Critical"

    vuln_count = sum(p["vulnerability_count"] for p in results)
    outdated_count = sum(1 for p in results if p["status"] == "Outdated")
    abandoned_count = sum(1 for p in results if p["activity"] == "ABANDONED")

    generated_at = datetime.now().strftime("%B %d, %Y at %H:%M")

    rows_html = ""
    for package in results:

        if package["health_score"] >= 80:
            health_class = "badge-healthy"
        elif package["health_score"] >= 60:
            health_class = "badge-warning"
        else:
            health_class = "badge-danger"

        if package["status"] == "Up-to-Date":
            status_class = "badge-healthy"
        elif package["status"] == "Outdated":
            status_class = "badge-danger"
        else:
            status_class = "badge-neutral"

        if package["activity"] == "ACTIVE":
            activity_class = "badge-healthy"
        elif package["activity"] == "STALE":
            activity_class = "badge-warning"
        elif package["activity"] == "ABANDONED":
            activity_class = "badge-danger"
        else:
            activity_class = "badge-neutral"

        vuln_badge = (
            f'<span class="badge badge-danger">{package["vulnerability_count"]}</span>'
            if package["vulnerability_count"] > 0
            else f'<span class="badge badge-healthy">0</span>'
        )

        rows_html += f"""
            <tr>
                <td class="pkg-name">{package['name']}</td>
                <td><code>{package['current_version']}</code></td>
                <td><code>{package['latest_version']}</code></td>
                <td><span class="badge {status_class}">{package['status']}</span></td>
                <td>{vuln_badge}</td>
                <td>{package['stars']}</td>
                <td><span class="badge {activity_class}">{package['activity']}</span></td>
                <td>
                    <span class="badge {health_class}">
                        {package['health_score']}/100
                    </span>
                </td>
            </tr>
        """

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>PyHealth Report</title>
    <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}

        :root {{
            --bg: #0f1117;
            --surface: #1a1d27;
            --surface-2: #22263a;
            --border: #2e3250;
            --text: #e2e8f0;
            --text-muted: #64748b;
            --green: #22c55e;
            --yellow: #f59e0b;
            --red: #ef4444;
            --blue: #3b82f6;
            --accent: #6366f1;
        }}

        body {{
            font-family: 'IBM Plex Sans', sans-serif;
            background: var(--bg);
            color: var(--text);
            min-height: 100vh;
            padding: 40px 24px;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
        }}

        /* Header */
        .header {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 40px;
            padding-bottom: 24px;
            border-bottom: 1px solid var(--border);
        }}

        .header-left {{
            display: flex;
            align-items: center;
            gap: 12px;
        }}

        .logo {{
            width: 36px;
            height: 36px;
            background: var(--accent);
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 18px;
        }}

        .header h1 {{
            font-size: 22px;
            font-weight: 700;
            letter-spacing: -0.3px;
        }}

        .header h1 span {{
            color: var(--accent);
        }}

        .meta {{
            font-size: 13px;
            color: var(--text-muted);
            font-family: 'IBM Plex Mono', monospace;
        }}

        /* Score + Stats row */
        .summary {{
            display: grid;
            grid-template-columns: 240px 1fr;
            gap: 20px;
            margin-bottom: 32px;
        }}

        .score-card {{
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 14px;
            padding: 28px;
            text-align: center;
            position: relative;
            overflow: hidden;
        }}

        .score-card::before {{
            content: '';
            position: absolute;
            top: -40px; left: -40px;
            width: 160px; height: 160px;
            background: {score_color}18;
            border-radius: 50%;
            pointer-events: none;
        }}

        .score-number {{
            font-size: 56px;
            font-weight: 700;
            color: {score_color};
            font-family: 'IBM Plex Mono', monospace;
            line-height: 1;
            margin-bottom: 6px;
        }}

        .score-sub {{
            font-size: 13px;
            color: {score_color};
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.8px;
            margin-bottom: 4px;
        }}

        .score-label {{
            font-size: 12px;
            color: var(--text-muted);
        }}

        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 16px;
            align-content: start;
        }}

        .stat-card {{
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 20px;
        }}

        .stat-value {{
            font-size: 32px;
            font-weight: 700;
            font-family: 'IBM Plex Mono', monospace;
            margin-bottom: 4px;
        }}

        .stat-label {{
            font-size: 12px;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 0.6px;
        }}

        /* Table */
        .table-wrapper {{
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 14px;
            overflow: hidden;
        }}

        .table-header {{
            padding: 16px 24px;
            border-bottom: 1px solid var(--border);
            display: flex;
            align-items: center;
            justify-content: space-between;
        }}

        .table-title {{
            font-size: 14px;
            font-weight: 600;
            color: var(--text);
        }}

        .table-count {{
            font-size: 12px;
            color: var(--text-muted);
            font-family: 'IBM Plex Mono', monospace;
            background: var(--surface-2);
            padding: 3px 10px;
            border-radius: 20px;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
        }}

        thead th {{
            padding: 11px 16px;
            text-align: left;
            font-size: 11px;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.7px;
            color: var(--text-muted);
            background: var(--surface-2);
            border-bottom: 1px solid var(--border);
            white-space: nowrap;
        }}

        tbody td {{
            padding: 13px 16px;
            font-size: 13px;
            border-bottom: 1px solid var(--border);
            vertical-align: middle;
        }}

        tbody tr:last-child td {{
            border-bottom: none;
        }}

        tbody tr:hover td {{
            background: #ffffff06;
        }}

        .pkg-name {{
            font-weight: 600;
            font-size: 14px;
        }}

        code {{
            font-family: 'IBM Plex Mono', monospace;
            font-size: 12px;
            color: var(--text-muted);
        }}

        /* Badges */
        .badge {{
            display: inline-block;
            padding: 3px 10px;
            border-radius: 20px;
            font-size: 11px;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            white-space: nowrap;
        }}

        .badge-healthy  {{ background: #22c55e1a; color: #22c55e; border: 1px solid #22c55e33; }}
        .badge-warning  {{ background: #f59e0b1a; color: #f59e0b; border: 1px solid #f59e0b33; }}
        .badge-danger   {{ background: #ef44441a; color: #ef4444; border: 1px solid #ef444433; }}
        .badge-neutral  {{ background: #64748b1a; color: #94a3b8; border: 1px solid #64748b33; }}

        /* Footer */
        .footer {{
            margin-top: 32px;
            text-align: center;
            font-size: 12px;
            color: var(--text-muted);
        }}

        .footer a {{
            color: var(--accent);
            text-decoration: none;
        }}
    </style>
</head>
<body>
<div class="container">

    <div class="header">
        <div class="header-left">
            <div class="logo">🔍</div>
            <h1>Py<span>Health</span></h1>
        </div>
        <div class="meta">Generated {generated_at}</div>
    </div>

    <div class="summary">

        <div class="score-card">
            <div class="score-number">{project_score}</div>
            <div class="score-sub">{score_label}</div>
            <div class="score-label">Overall Project Score / 100</div>
        </div>

        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-value" style="color: var(--blue)">{len(results)}</div>
                <div class="stat-label">Packages Scanned</div>
            </div>
            <div class="stat-card">
                <div class="stat-value" style="color: {'var(--red)' if vuln_count > 0 else 'var(--green)'}">{vuln_count}</div>
                <div class="stat-label">Vulnerabilities</div>
            </div>
            <div class="stat-card">
                <div class="stat-value" style="color: {'var(--yellow)' if outdated_count > 0 else 'var(--green)'}">{outdated_count}</div>
                <div class="stat-label">Outdated</div>
            </div>
            <div class="stat-card">
                <div class="stat-value" style="color: {'var(--red)' if abandoned_count > 0 else 'var(--green)'}">{abandoned_count}</div>
                <div class="stat-label">Abandoned</div>
            </div>
            <div class="stat-card">
                <div class="stat-value" style="color: var(--green)">{sum(1 for p in results if p['status'] == 'Up-to-Date')}</div>
                <div class="stat-label">Up-to-Date</div>
            </div>
            <div class="stat-card">
                <div class="stat-value" style="color: var(--green)">{sum(1 for p in results if p['activity'] == 'ACTIVE')}</div>
                <div class="stat-label">Active Repos</div>
            </div>
        </div>

    </div>

    <div class="table-wrapper">
        <div class="table-header">
            <span class="table-title">Package Details</span>
            <span class="table-count">{len(results)} packages</span>
        </div>
        <table>
            <thead>
                <tr>
                    <th>Package</th>
                    <th>Current</th>
                    <th>Latest</th>
                    <th>Status</th>
                    <th>Vulns</th>
                    <th>Stars</th>
                    <th>Activity</th>
                    <th>Health</th>
                </tr>
            </thead>
            <tbody>
                {rows_html}
            </tbody>
        </table>
    </div>

    <div class="footer">
        Generated by <a href="https://github.com/prabanjan-ux/pyhealth">PyHealth</a> &mdash; Python Dependency Health Analyzer
    </div>

</div>
</body>
</html>"""

    with open(filename, "w", encoding="utf-8") as file:
        file.write(html)

    print(f"HTML report generated: {filename}")