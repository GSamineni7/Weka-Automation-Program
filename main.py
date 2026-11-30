import subprocess
import pandas as pd
from openpyxl import load_workbook

# Load the Excelsheet
workbook = load_workbook("/Users/geethikasamineni/Desktop/Everything/Code/Weka-Automation/Runs.xlsx")
worksheet = workbook["Master Doc of all Runs"]

weka_path = "/Applications/weka-3.8.7.app/Contents/app/weka.jar"
sheet = pd.read_excel("/Users/geethikasamineni/Desktop/Everything/Code/Weka-Automation/Runs.xlsx", sheet_name="Master Doc of all Runs")

for index, row in sheet.iterrows():
    #-------Training Data Set depending on Sheet--------#
    if row["Data Set"] == "Web-Attacks" and row["Attributes"]==1:
        training_path = "/Users/geethikasamineni/Desktop/Everything/CCSU/Testing Files/1.WebAttacksSampled.arff"
    elif row["Data Set"] == "Web-Attacks" and row["Attributes"]==9:
        training_path = "/Users/geethikasamineni/Desktop/Everything/CCSU/Testing Files/9.WebAttacksSampled(Remove mean<.2 & max<.5).arff"
    elif row["Data Set"] == "Web-Attacks" and row["Attributes"]==5:
        training_path = "/Users/geethikasamineni/Desktop/Everything/CCSU/Testing Files/5.WebAttacksSampled(Remove mean<.2).arff"
    #- - - - - - - - - - - - - - - - - - - - - - - - - -#
    elif row["Data Set"] == "Infiltration" and row["Attributes"]==1:
        training_path = "/Users/geethikasamineni/Desktop/Everything/CCSU/Testing Files/1.InfiltrationSampled.arff"
    #- - - - - - - - - - - - - - - - - - - - - - - - - -#
    elif row["Data Set"] == "PortScan" and row["Attributes"]==1:
        training_path = "/Users/geethikasamineni/Desktop/Everything/CCSU/Testing Files/1.PortscanSampled.arff"
    #- - - - - - - - - - - - - - - - - - - - - - - - - -#
    elif row["Data Set"] == "Heartbleed" and row["Attributes"]==1:
        training_path = "/Users/geethikasamineni/Desktop/Everything/CCSU/Testing Files/1.HeartbleedOnlySampled.arff"
    #- - - - - - - - - - - - - - - - - - - - - - - - - -#
    elif row["Data Set"] == "DDos" and row["Attributes"]==1:
        training_path = "/Users/geethikasamineni/Desktop/Everything/CCSU/Testing Files/1.DDos-Sampled.arff"
    #- - - - - - - - - - - - - - - - - - - - - - - - - -#
    elif row["Data Set"] == "Web-Attacks,Infiltration" and row["Attributes"]==1:
        training_path = "/Users/geethikasamineni/Desktop/Everything/CCSU/Testing Files/1.WebAttacksSampled+Inflitration.arff"
    elif row["Data Set"] == "Web-Attacks,Infiltration" and row["Attributes"]==2:
        training_path = "/Users/geethikasamineni/Desktop/Everything/CCSU/Testing Files/2.WebAttacksSampled+Inflitration(Remove mean<.05).arff"
    elif row["Data Set"] == "Web-Attacks,Infiltration" and row["Attributes"]==3:
        training_path = "/Users/geethikasamineni/Desktop/Everything/CCSU/Testing Files/3.WebAttacksSampled+Inflitration(Remove mean<.1).arff"
    elif row["Data Set"] == "Web-Attacks,Infiltration" and row["Attributes"]==4:
        training_path = "/Users/geethikasamineni/Desktop/Everything/CCSU/Testing Files/4.WebAttacksSampled+Inflitration(Remove mean<.15).arff"
    elif row["Data Set"] == "Web-Attacks,Infiltration" and row["Attributes"]==5:
        training_path = "/Users/geethikasamineni/Desktop/Everything/CCSU/Testing Files/5.WebAttacksSampled+Inflitration(Remove mean<.2).arff"
    elif row["Data Set"] == "Web-Attacks,Infiltration" and row["Attributes"]==6:
        training_path = "/Users/geethikasamineni/Desktop/Everything/CCSU/Testing Files/6.WebAttacksSampled+Inflitration(Remove mean<.25).arff"
    elif row["Data Set"] == "Web-Attacks,Infiltration" and row["Attributes"]==7:
        training_path = "/Users/geethikasamineni/Desktop/Everything/CCSU/Testing Files/7.WebAttacksSampled+Inflitration(Remove mean<.3).arff"
    elif row["Data Set"] == "Web-Attacks,Infiltration" and row["Attributes"]==8:
        training_path = "/Users/geethikasamineni/Desktop/Everything/CCSU/Testing Files/8.WebAttacksSampled+Inflitration(Remove mean<.35).arff"
    #---------------------------------------------------#

    #-------Testing Data Set depending on Sheet--------#
    if row["Testing"] == "Web-Attacks":
        testing_path = "/Users/geethikasamineni/Desktop/Everything/CCSU/Testing Files/1.WebAttacksSampled.arff"
    #- - - - - - - - - - - - - - - - - - - - - - - - - -#
    elif row["Testing"] == "Infiltration":
        testing_path = "/Users/geethikasamineni/Desktop/Everything/CCSU/Testing Files/1.InfiltrationSampled.arff"
    #- - - - - - - - - - - - - - - - - - - - - - - - - -#
    elif row["Testing"] == "PortScan":
        testing_path = "/Users/geethikasamineni/Desktop/Everything/CCSU/Testing Files/1.PortscanSampled.arff"
    #- - - - - - - - - - - - - - - - - - - - - - - - - -#
    elif row["Testing"] == "Heartbleed":
        testing_path = "/Users/geethikasamineni/Desktop/Everything/CCSU/Testing Files/1.HeartbleedOnlySampled.arff"
    #- - - - - - - - - - - - - - - - - - - - - - - - - -#
    elif row["Testing"] == "DDos":
        testing_path = "/Users/geethikasamineni/Desktop/Everything/CCSU/Testing Files/1.DDos-Sampled.arff"
    #- - - - - - - - - - - - - - - - - - - - - - - - - -#
    elif row["Testing"] == "Web-Attacks,Infiltration":
        testing_path = "/Users/geethikasamineni/Desktop/Everything/CCSU/Testing Files/1.WebAttacksSampled+Inflitration.arff"
    #---------------------------------------------------#

    print("Excel row:", index + 2)
    print("Model:", repr(row["Model"]))

    #-------Setting command depending on classifier------#
    model = str(row["Model"]).strip().lower()
    if model == "j48":
        command = [
            "java",
            "--add-opens=java.base/java.lang=ALL-UNNAMED",
            "-cp",
            weka_path,
            "weka.classifiers.misc.InputMappedClassifier",
            "-t", training_path,
            "-W", "weka.classifiers.trees.J48"
        ]
    elif model == "ibk":
        command = [
            "java",
            "--add-opens=java.base/java.lang=ALL-UNNAMED",
            "-cp",
            weka_path,
            "weka.classifiers.misc.InputMappedClassifier",
            "-t", training_path,
            "-W", "weka.classifiers.lazy.IBk"
        ]
    else:
        print(f"Skipping row {index + 2}: Unknown model {row['Model']!r}")
        continue
    #---------------------------------------------------#

    #------------------Cross Validation-----------------#
    if row["Testing"] == row["Data Set"]:
        command.extend(["-x", "10"])
    else:
        command.extend(["-T", testing_path])
    #---------------------------------------------------#

    #-----------------IBK Setting Changes----------------#   
    if model == "ibk":
        # Set KNN
        command.extend(["--", "-K", str(int(row["KNN"]))])

        # Set distance weighting
        weighting = row["Distance"]

        if pd.isna(weighting):
            pass
        elif str(weighting).strip().lower() == "1/distance":
            command.append("-I")
        elif str(weighting).strip().lower() == "1-distance":
            command.append("-F")
        else:
            raise ValueError(f"Unknown distance weighting: {weighting}")
    #---------------------------------------------------#

    result = subprocess.run(
        command,
        capture_output=True,
        text=True
    )

    output = result.stdout

    if result.returncode != 0 or "=== Confusion Matrix ===" not in output:
        print(f"Error on Excel row {index + 2}")
        print(result.stderr)
        print(output)
        continue

    # Extract the confusion matrix section
    matrixSection = output.split("=== Confusion Matrix ===")[1]

    # Split the section into individual lines
    lines = matrixSection.strip().splitlines()

    # Extract the two rows of the confusion matrix
    maliciousRow = lines[1].split("|")[0].split()
    benignRow = lines[2].split("|")[0].split()

    # Convert the values into integers
    TP = int(maliciousRow[0])
    FN = int(maliciousRow[1])
    FP = int(benignRow[0])
    TN = int(benignRow[1])

    # Write results to Excel
    worksheet[f"G{index + 2}"] = TP
    worksheet[f"J{index + 2}"] = TN
    worksheet[f"H{index + 2}"] = FP
    worksheet[f"I{index + 2}"] = FN

    # Save after writing
    workbook.save("/Users/geethikasamineni/Desktop/Everything/Code/Weka-Automation/Runs.xlsx")

    print(f"Saved row {index + 2}: TP={TP}, TN={TN}, FP={FP}, FN={FN}")


workbook.save("/Users/geethikasamineni/Desktop/Everything/Code/Weka-Automation/Runs.xlsx")

