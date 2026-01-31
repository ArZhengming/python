import pandas as pd
from docx import Document


try:
    import pandas as pd
    print("pandas 版本:", pd.__version__)
    print("pandas 已成功安装")
except ImportError:
    print("pandas 未安装")

try:
    from docx import Document
    print("python-docx 已成功安装")
except ImportError:
    print("python-docx 未安装")

def replace_placeholders(doc, replacements):
    for paragraph in doc.paragraphs:
        for key, value in replacements.items():
            if key in paragraph.text:
                paragraph.text = paragraph.text.replace(key, str(value))
    return doc


def generate_payment_applications(excel_file_path, word_template_path, output_folder):
    # 读取Excel文件
    df = pd.read_excel(excel_file_path)

    # 打开Word模板
    doc_template = Document(word_template_path)

    for index, row in df.iterrows():
        new_doc = Document()
        for element in doc_template.element.body:
            new_doc.element.body.append(element)

        replacements = {
            "{姓名}": row["姓名"],
            "{实发工资}": row["实发工资"],
            "{开户银行}": row["开户银行"],
            "{账号}": row["账号"],
            "{身份证号码}": row["身份证号码"],
            "{手机号}": row["手机号"]
        }

        new_doc = replace_placeholders(new_doc, replacements)

        output_file_path = f"{output_folder}/委托代付工资申请 - {row['姓名']}.docx"
        new_doc.save(output_file_path)


if __name__ == "__main__":
    excel_file_path = "D:\\BaiduSyncdisk\\曾新公路\\工资发放\\2024年11月份\\曾新公路工资表.xlsx"
    word_template_path = "D:\\temp\\委托代付工资申请_temp.docx"
    output_folder = "D:\\BaiduSyncdisk\\曾新公路\\工资发放\\2024年11月份\\"
    generate_payment_applications(excel_file_path, word_template_path, output_folder)