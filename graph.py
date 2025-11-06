import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import sys
import os
from datetime import datetime

def create_macros_pie_chart(carbs, protein, fat):
    print("Starting to create pie chart...")
    try:
        # Convert string values to float and remove 'g'
        carbs = float(str(carbs).replace('g', ''))
        protein = float(str(protein).replace('g', ''))
        fat = float(str(fat).replace('g', ''))
        
        # Data for pie chart
        labels = ['Carbohydrates', 'Protein', 'Fat']
        sizes = [carbs, protein, fat]
        colors = ['#FF9999', '#66B2FF', '#99FF99']
        explode = (0.1, 0, 0)  # Explode the carbs slice
        
        # Create figure with a light background
        plt.figure(figsize=(10, 8))
        plt.style.use('default')  # Use default style instead of seaborn
        
        # Create pie chart
        plt.pie(sizes, explode=explode, labels=labels, colors=colors,
                autopct='%1.1f%%', shadow=True, startangle=90)
        
        # Equal aspect ratio ensures that pie is drawn as a circle
        plt.axis('equal')
        
        # Calculate calories
        calories = {
            'Carbohydrates': sizes[0] * 4,  # 4 calories per gram
            'Protein': sizes[1] * 4,        # 4 calories per gram
            'Fat': sizes[2] * 9             # 9 calories per gram
        }
        total_calories = sum(calories.values())
        total_grams = sum(sizes)

        # Add title with total grams and calories
        plt.title(f'Macronutrient Distribution\nTotal: {total_grams:.1f}g ({total_calories:.1f} calories)', pad=20)
        
        # Add legend with both grams and calories
        legend_labels = [
            f'{label} ({size:.1f}g, {cal:.1f} cal)'
            for label, size, cal in zip(labels, sizes, calories.values())
        ]
        plt.legend(labels=legend_labels, loc="center left", bbox_to_anchor=(1, 0, 0.5, 1))

        # Save the plot and open it
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        save_path = f'macro_chart_{timestamp}.png'
        plt.savefig(save_path, bbox_inches='tight', dpi=300)
        plt.close()
        
        # Open the saved image
        print(f"Opening chart: {save_path}")
        os.startfile(os.path.abspath(save_path))
        return True
        
    except Exception as e:
        print(f"Error generating chart: {str(e)}")
        return False

if __name__ == "__main__":
    # If arguments provided, use them
    if len(sys.argv) > 3:
        create_macros_pie_chart(sys.argv[1], sys.argv[2], sys.argv[3])
    else:
        # Try to read from macros_data.json if it exists
        try:
            import json
            with open('macros_data.json', 'r') as f:
                data = json.load(f)
                create_macros_pie_chart(data['carbs'], data['protein'], data['fat'])
        except FileNotFoundError:
            # Example values if no file found
            print("No macros_data.json found, using example values...")
            create_macros_pie_chart(120, 80, 40)
        except Exception as e:
            print(f"Error reading macros_data.json: {str(e)}")
            print("Using example values instead...")
            create_macros_pie_chart(120, 80, 40)
