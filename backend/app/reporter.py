import json
from app.models import AnalysisResult

class Reporter:
    def __init__(self):
        pass

    def generate_json_report(self, analysis_result: AnalysisResult) -> str:
        """
        Generates a JSON string representation of the analysis result.
        """
        return analysis_result.model_dump_json(indent=2)

    def generate_html_report(self, analysis_result: AnalysisResult) -> str:
        """
        Generates a simple HTML report.
        """
        # In a real app, use Jinja2 templates. For now, simple string formatting.
        menu = analysis_result.menu
        summary = analysis_result.summary
        
        html = f"""
        <html>
        <head>
            <title>Vegan Analysis: {menu.restaurant_name}</title>
            <style>
                body {{ font-family: sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }}
                .summary {{ background: #f0fdf4; padding: 20px; border-radius: 8px; margin-bottom: 20px; }}
                .section {{ margin-bottom: 30px; }}
                .item {{ border-bottom: 1px solid #eee; padding: 10px 0; }}
                .tag {{ display: inline-block; padding: 2px 8px; border-radius: 4px; font-size: 0.8em; font-weight: bold; }}
                .VEGAN {{ background: #dcfce7; color: #166534; }}
                .MODIFIABLE {{ background: #fef9c3; color: #854d0e; }}
                .NOT_VEGAN {{ background: #fee2e2; color: #991b1b; }}
                .AMBIGUOUS {{ background: #f3f4f6; color: #374151; }}
            </style>
        </head>
        <body>
            <h1>Vegan Analysis for {menu.restaurant_name}</h1>
            <div class="summary">
                <h2>Summary</h2>
                <p>Total Items: {summary['total_items']}</p>
                <p>Vegan: {summary['vegan_items']}</p>
                <p>Modifiable: {summary['modifiable_items']}</p>
                <p>Ambiguous: {summary['ambiguous_items']}</p>
            </div>
            
            <div class="menu">
        """
        
        for section in menu.sections:
            html += f"<div class='section'><h3>{section.name}</h3>"
            for item in section.items:
                html += f"""
                <div class='item'>
                    <h4>{item.name} <span class='tag {item.vegan_status.value}'>{item.vegan_status.value}</span></h4>
                    <p>{item.description or ''}</p>
                    <p><em>{item.explanation}</em></p>
                """
                if item.modifications:
                    html += f"<p><strong>Modifications:</strong> {', '.join(item.modifications)}</p>"
                html += "</div>"
            html += "</div>"
            
        html += """
            </div>
        </body>
        </html>
        """
        return html
