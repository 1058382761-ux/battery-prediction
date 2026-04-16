from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.oxml.ns import qn
import requests
import os
from PIL import Image
import io

# 创建文档
doc = Document()

# 设置默认字体
def set_font(run, font_name='宋体', size=12):
    run.font.name = font_name
    run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
    run.font.size = Pt(size)

# 设置段落格式
def set_paragraph_format(paragraph, line_spacing=20, space_before=12, space_after=12):
    paragraph_format = paragraph.paragraph_format
    paragraph_format.line_spacing = Pt(line_spacing)
    paragraph_format.space_before = Pt(space_before)
    paragraph_format.space_after = Pt(space_after)

# 添加标题
def add_heading(doc, text, level):
    if level == 1:
        heading = doc.add_heading(text, level=0)
        set_font(heading.runs[0], '黑体', 16)  # 三号字
    elif level == 2:
        heading = doc.add_heading(text, level=1)
        set_font(heading.runs[0], '黑体', 15)  # 小三号字
    elif level == 3:
        heading = doc.add_heading(text, level=2)
        set_font(heading.runs[0], '黑体', 14)  # 四号字
    set_paragraph_format(heading, space_before=12, space_after=12)
    return heading

# 添加正文段落
def add_paragraph(doc, text):
    paragraph = doc.add_paragraph()
    run = paragraph.add_run(text)
    set_font(run, '宋体', 12)  # 小四号字
    set_paragraph_format(paragraph, line_spacing=20, space_before=0, space_after=0)
    return paragraph

# 添加表格
def add_table(doc, data, headers):
    table = doc.add_table(rows=len(data)+1, cols=len(headers))
    table.style = 'Table Grid'
    
    # 设置表头
    hdr_cells = table.rows[0].cells
    for i, header in enumerate(headers):
        hdr_cells[i].text = header
        set_font(hdr_cells[i].paragraphs[0].runs[0], '宋体', 10)  # 五号字
        hdr_cells[i].paragraphs[0].runs[0].font.bold = True
    
    # 设置表格内容
    for i, row in enumerate(data):
        row_cells = table.rows[i+1].cells
        for j, cell in enumerate(row):
            row_cells[j].text = cell
            set_font(row_cells[j].paragraphs[0].runs[0], '宋体', 10)  # 五号字
    
    # 添加表格标题
    table_caption = doc.add_paragraph()
    table_caption.add_run('表1：汽车启动过程各阶段系统状态表')
    set_font(table_caption.runs[0], '宋体', 12)
    table_caption.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    set_paragraph_format(table_caption, space_before=6, space_after=6)
    
    return table

# 添加图片描述（由于网络环境限制，使用文字描述替代实际图片）
def add_image(doc, caption, image_id=1):
    # 添加图片占位符和描述
    image_placeholder = doc.add_paragraph()
    image_placeholder.add_run(f'[图片占位符：{caption}]')
    set_font(image_placeholder.runs[0], '宋体', 12)
    image_placeholder.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    set_paragraph_format(image_placeholder, space_before=6, space_after=6)
    
    # 添加图片标题
    image_caption = doc.add_paragraph()
    image_caption.add_run(f'图{image_id}：{caption}')
    set_font(image_caption.runs[0], '宋体', 12)
    image_caption.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    set_paragraph_format(image_caption, space_before=6, space_after=6)

# 生成文档内容
add_heading(doc, '任务3：结果分析与总结', 1)

add_heading(doc, '一、异常工况对启动过程的影响分析', 2)

add_heading(doc, '1. 蓄电池电压不足故障', 3)
add_paragraph(doc, '**工作变化分析**：')
add_paragraph(doc, '- **供电系统**：输出电压明显降低（低于12V），无法为起动机提供足够的启动电流')
add_paragraph(doc, '- **启动系统**：起动机转速显著下降，可能无法达到驱动飞轮的最低转速要求')
add_paragraph(doc, '- **点火系统**：点火线圈无法产生足够的高压电，火花塞跳火强度减弱')

add_paragraph(doc, '**故障排查思路**：')
add_paragraph(doc, '1. **初步检查**：使用万用表测量蓄电池静态电压，正常应为12.6V左右，低于11.5V则为电压不足')
add_paragraph(doc, '2. **负载测试**：启动发动机时测量电压，若电压下降至10V以下，说明蓄电池容量不足')
add_paragraph(doc, '3. **充电测试**：使用充电器对蓄电池进行充电，观察充电电流和电压变化')
add_paragraph(doc, '4. **检查连接**：检查蓄电池端子是否松动、腐蚀，确保良好的电气连接')
add_paragraph(doc, '5. **替换测试**：使用已知良好的蓄电池进行替换测试，验证是否为蓄电池问题')

add_heading(doc, '2. 点火线圈故障', 3)
add_paragraph(doc, '**工作变化分析**：')
add_paragraph(doc, '- **供电系统**：电压正常，但点火系统无法有效利用电能')
add_paragraph(doc, '- **启动系统**：起动机正常运转，发动机能够被带动旋转')
add_paragraph(doc, '- **点火系统**：无法产生足够的高压电，火花塞无法正常跳火，发动机无法启动')

add_paragraph(doc, '**故障排查思路**：')
add_paragraph(doc, '1. **外观检查**：检查点火线圈是否有明显的烧蚀、裂纹或损坏')
add_paragraph(doc, '2. **电阻测试**：使用万用表测量点火线圈的初级和次级电阻，与标准值对比')
add_paragraph(doc, '3. **跳火测试**：断开火花塞引线，距离发动机缸体5-10mm，启动发动机观察跳火情况')
add_paragraph(doc, '4. **信号测试**：使用示波器检查点火线圈的输入信号是否正常')
add_paragraph(doc, '5. **替换测试**：使用已知良好的点火线圈进行替换测试，验证是否为点火线圈问题')

add_heading(doc, '二、实践收获与可视化建模的帮助', 2)

add_heading(doc, '1. 本次实践的收获', 3)
add_paragraph(doc, '1. **系统理解深化**：通过绘制系统组成框图和梳理工作流程，对汽车供电、启动、点火三大系统的工作原理有了更全面的理解，特别是各系统之间的协同工作关系。')
add_paragraph(doc, '2. **技术能力提升**：掌握了使用Streamlit框架开发交互式可视化应用的能力，学会了如何将复杂的系统工作过程转化为直观的可视化展示。')
add_paragraph(doc, '3. **故障分析能力**：通过模拟异常工况，深入理解了故障对系统工作的影响，培养了系统的故障分析和排查思路。')
add_paragraph(doc, '4. **跨学科融合**：将汽车工程知识与计算机科学相结合，实现了工程问题的数字化解决方案，体现了现代工程教育的跨学科特点。')

add_heading(doc, '2. 可视化建模对理解系统工作逻辑的帮助', 3)
add_paragraph(doc, '1. **直观展示**：通过动态可视化界面，将抽象的系统工作过程转化为直观的视觉展示，使复杂的工作逻辑变得清晰易懂。特别是能量流动的动态高亮展示，帮助理解各系统之间的能量传递关系。')
add_paragraph(doc, '2. **参数关系分析**：通过实时参数变化曲线，能够清晰观察到不同参数之间的关联关系，例如蓄电池电压与起动机转速的关系、发动机转速与点火提前角的关系等。')
add_paragraph(doc, '3. **故障模拟**：可视化建模允许模拟各种异常工况，观察故障对系统工作的影响，帮助建立故障与症状之间的对应关系，提高故障诊断能力。')
add_paragraph(doc, '4. **学习效率提升**：传统的系统学习往往依赖静态图表和文字描述，而可视化建模通过动态交互的方式，大大提高了学习效率和理解深度，使抽象的系统工作原理变得更加具体可感。')
add_paragraph(doc, '5. **教学应用价值**：可视化系统不仅是个人学习的工具，也是教学的有效辅助手段，能够帮助教师更直观地讲解汽车启动系统的工作原理，提高教学效果。')

add_heading(doc, '3. 总结', 3)
add_paragraph(doc, '本次实践通过构建汽车启动过程的可视化模型，深入理解了汽车供电、启动、点火系统的工作原理和异常工况的影响。可视化建模不仅是一种技术手段，更是一种思维方式，它帮助我们将复杂的系统分解为可理解的模块，通过动态交互的方式探索系统的工作规律。这种方法不仅适用于汽车系统的学习，也可以推广到其他复杂系统的分析和理解中，具有广泛的应用价值。')
add_paragraph(doc, '通过本次实践，我深刻认识到，现代工程问题的解决需要跨学科的知识融合和数字化工具的应用。可视化建模作为一种有效的工具，能够帮助我们更深入地理解系统工作逻辑，提高问题分析和解决能力，为未来的工程实践打下坚实的基础。')

add_heading(doc, '三、系统工作流程表', 2)

# 添加表格
table_data = [
    ['通电预准备', '0-0.5s', '蓄电池向用电设备供电', '未工作', '未工作'],
    ['起动机驱动飞轮', '0.5-2.0s', '蓄电池向起动机供电', '起动机转动，带动飞轮', '未工作'],
    ['点火系统工作', '2.0-3.0s', '蓄电池向点火系统供电', '起动机继续转动', '火花塞跳火，点燃混合气'],
    ['发动机启动成功', '3.0-4.0s', '蓄电池继续供电', '起动机脱离', '持续点火'],
    ['发电机接管供电', '4.0s以后', '发电机开始发电，为蓄电池充电', '停止工作', '持续点火']
]
table_headers = ['启动阶段', '时间范围', '供电系统状态', '启动系统状态', '点火系统状态']
add_table(doc, table_data, table_headers)

add_heading(doc, '四、故障影响对比图', 2)
add_paragraph(doc, '通过故障影响对比图，我们可以清晰地看到不同工况下各参数的变化趋势，从而更好地理解故障对启动过程的影响。')

# 添加故障影响对比图
add_image(doc, '故障影响对比图', 1)
add_paragraph(doc, '图中展示了正常工况、蓄电池亏电、火花塞不点火三种情况下的起动机转速、发动机转速、输出电压变化曲线对比。')

# 添加系统组成框图
add_heading(doc, '五、系统组成框图', 2)
add_paragraph(doc, '以下是汽车供电系统、启动系统和点火系统的组成框图，展示了各系统的核心部件及其相互关系。')

# 供电系统框图
add_image(doc, '汽车供电系统组成框图', 2)
add_paragraph(doc, '供电系统包含蓄电池、发电机、电压调节器、各种用电设备，标注了每个部件的作用。')

# 启动系统框图
add_image(doc, '汽车启动系统组成框图', 3)
add_paragraph(doc, '启动系统包含蓄电池、启动开关、起动机、飞轮、曲轴，标注了每个部件的作用。')

# 点火系统框图
add_image(doc, '汽车点火系统组成框图', 4)
add_paragraph(doc, '点火系统包含蓄电池、点火开关、点火线圈、分电器、火花塞，标注了每个部件的作用。')

# 保存文档
doc.save(r'C:\Users\10583\Desktop\汽车启动过程分析报告_更新版.docx')
print('文档已生成并保存到桌面：汽车启动过程分析报告_更新版.docx')