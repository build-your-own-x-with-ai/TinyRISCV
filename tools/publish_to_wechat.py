#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信公众号文章发布工具
"""

import requests
import json
import sys

# 公众号配置
APPID = "wx44ccb362111beb21"
APPSECRET = "58c2aee214d83da30b9291678b3b99ad"

def get_access_token():
    """获取 access_token"""
    url = f"https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid={APPID}&secret={APPSECRET}"

    try:
        response = requests.get(url)
        response.encoding = 'utf-8'
        result = response.json()

        if 'access_token' in result:
            print(f"✅ 获取 access_token 成功")
            return result['access_token']
        else:
            print(f"❌ 获取 access_token 失败: {result}")
            return None
    except Exception as e:
        print(f"❌ 请求失败: {e}")
        return None

def upload_permanent_image(access_token, image_path):
    """上传永久图片素材（用于图文消息封面）"""
    url = f"https://api.weixin.qq.com/cgi-bin/material/add_material?access_token={access_token}&type=image"

    try:
        with open(image_path, 'rb') as f:
            files = {'media': (image_path.split('/')[-1], f, 'image/png')}
            data = {'description': json.dumps({"title": "Tiny RISC-V", "introduction": "RISC-V 处理器"})}
            response = requests.post(url, files=files, data=data)
            response.encoding = 'utf-8'
            result = response.json()

            if 'media_id' in result:
                print(f"✅ 永久图片上传成功: {image_path}")
                print(f"   Media ID: {result['media_id']}")
                return result['media_id']
            else:
                print(f"❌ 永久图片上传失败: {result}")
                return None
    except Exception as e:
        print(f"❌ 永久图片上传异常: {e}")
        return None

def add_draft(access_token, title, content, author="AI开发日志", thumb_media_id=None):
    """添加草稿"""
    url = f"https://api.weixin.qq.com/cgi-bin/draft/add?access_token={access_token}"

    # 构建文章数据
    article_data = {
        "title": title,
        "author": author,
        "digest": "从零开始用 Verilog 实现一个教育级 RISC-V 处理器，支持 RV32I 基础指令集，单周期架构，完整的测试验证。",
        "content": content,
        "content_source_url": "https://iosdevlog.com",
        "need_open_comment": 0,
        "only_fans_can_comment": 0
    }

    # 只有提供了封面图才添加
    if thumb_media_id:
        article_data["thumb_media_id"] = thumb_media_id

    articles = {"articles": [article_data]}

    try:
        headers = {'Content-Type': 'application/json; charset=utf-8'}
        response = requests.post(url, data=json.dumps(articles, ensure_ascii=False).encode('utf-8'), headers=headers)
        response.encoding = 'utf-8'
        result = response.json()

        # 检查是否成功（有 media_id 就表示成功）
        if 'media_id' in result:
            print(f"✅ 草稿添加成功")
            print(f"   Media ID: {result.get('media_id')}")
            return result.get('media_id')
        elif result.get('errcode') == 0:
            print(f"✅ 草稿添加成功")
            print(f"   Media ID: {result.get('media_id')}")
            return result.get('media_id')
        else:
            print(f"❌ 草稿添加失败: {result}")
            return None
    except Exception as e:
        print(f"❌ 请求异常: {e}")
        return None

def convert_markdown_to_html(md_content):
    """将 Markdown 转换为微信公众号 HTML 格式"""

    # 移除 Jekyll front matter
    if md_content.startswith('---'):
        parts = md_content.split('---', 2)
        if len(parts) >= 3:
            md_content = parts[2].strip()

    html_content = md_content

    # 转换标题
    html_content = html_content.replace('# ', '<h1>').replace('\n', '</h1>\n', 1)
    html_content = html_content.replace('## ', '<h2>').replace('\n', '</h2>\n')
    html_content = html_content.replace('### ', '<h3>').replace('\n', '</h3>\n')
    html_content = html_content.replace('#### ', '<h4>').replace('\n', '</h4>\n')

    # 转换代码块
    import re

    # 代码块
    def replace_code_block(match):
        lang = match.group(1) or ''
        code = match.group(2)
        return f'<pre><code class="language-{lang}">{code}</code></pre>'

    html_content = re.sub(r'```(\w*)\n(.*?)```', replace_code_block, html_content, flags=re.DOTALL)

    # 行内代码
    html_content = re.sub(r'`([^`]+)`', r'<code>\1</code>', html_content)

    # 转换粗体
    html_content = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', html_content)

    # 转换斜体
    html_content = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', html_content)

    # 转换链接
    html_content = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', html_content)

    # 转换图片
    html_content = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', r'<img src="\2" alt="\1" />', html_content)

    # 转换列表
    lines = html_content.split('\n')
    in_list = False
    result_lines = []

    for line in lines:
        if line.strip().startswith('- ') or line.strip().startswith('* '):
            if not in_list:
                result_lines.append('<ul>')
                in_list = True
            item = line.strip()[2:]
            result_lines.append(f'<li>{item}</li>')
        elif line.strip().startswith(('1. ', '2. ', '3. ', '4. ', '5. ', '6. ', '7. ', '8. ', '9. ')):
            if not in_list:
                result_lines.append('<ol>')
                in_list = True
            item = line.strip().split('. ', 1)[1]
            result_lines.append(f'<li>{item}</li>')
        else:
            if in_list:
                result_lines.append('</ul>' if result_lines[-1].startswith('<li>') else '</ol>')
                in_list = False
            if line.strip():
                result_lines.append(f'<p>{line}</p>')
            else:
                result_lines.append('<br/>')

    if in_list:
        result_lines.append('</ul>')

    html_content = '\n'.join(result_lines)

    # 添加样式
    styled_html = f"""
<section style="font-size: 16px; color: #333; line-height: 1.8;">
{html_content}
</section>
"""

    return styled_html

def main():
    print("=" * 60)
    print("微信公众号文章发布工具")
    print("=" * 60)

    # 读取博客文章
    blog_file = "/Users/i/Code/iOSDevLog.github.io/_posts/2026-05-16-day-105-tiny-riscv.md"

    try:
        with open(blog_file, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"❌ 读取文件失败: {e}")
        return

    # 提取标题
    title = "Day 105: Tiny RISC-V - 从零开始用 Verilog 实现一个教育级 RISC-V 处理器"

    print(f"\n📝 文章标题: {title}")
    print(f"📄 文章长度: {len(content)} 字符")

    # 获取 access_token
    print("\n🔑 正在获取 access_token...")
    access_token = get_access_token()

    if not access_token:
        print("❌ 无法获取 access_token，退出")
        return

    # 转换 Markdown 到 HTML
    print("\n🔄 正在转换 Markdown 到 HTML...")
    html_content = convert_markdown_to_html(content)

    # 上传封面图
    print("\n📷 正在上传封面图...")
    cover_image = "/Users/i/Code/Build_Your_Onw_X_With_AI/TinyRISCV/Screenshots/RISCV_GCD.png"
    thumb_media_id = upload_permanent_image(access_token, cover_image)

    if not thumb_media_id:
        print("⚠️  封面图上传失败，将尝试不使用封面图")

    # 添加草稿
    print("\n📤 正在添加草稿到公众号...")
    media_id = add_draft(access_token, title, html_content, thumb_media_id=thumb_media_id)

    if media_id:
        print("\n" + "=" * 60)
        print("✅ 发布成功！")
        print("=" * 60)
        print("\n📋 后续步骤：")
        print("1. 登录微信公众平台: https://mp.weixin.qq.com")
        print("2. 进入【素材管理】->【草稿箱】")
        print("3. 找到刚才添加的文章")
        print("4. 编辑并发布")
        print("\n💡 提示：草稿已保存，您可以在公众号后台进一步编辑和美化")
    else:
        print("\n❌ 发布失败，请检查错误信息")

if __name__ == "__main__":
    main()
