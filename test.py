# 导入微信机器人工具包
import itchat

# 扫码登录微信（运行后会弹出二维码，下次不用再扫码）
itchat.auto_login(hotReload=True)

# 先给【文件传输助手】发测试消息
itchat.send("✅ 测试成功!Python自动发的微信消息!", toUserName="filehelper")
print("给文件传输助手发消息成功！")

# 3. 给【指定好友】发消息（请修改这里的昵称！）
target_nickname = "李素菊"  # <--- 改成你要发的人的真实昵称

# 查找这个好友
friends = itchat.search_friends(name=target_nickname)

if friends:
    # 找到好友，发送消息
    itchat.send("你好!这是Python脚本自动给你发的消息😎", toUserName=friends[0]["UserName"])
    print(f"给 {target_nickname} 发消息成功！")
else:
    print(f"没找到昵称叫 '{target_nickname}' 的好友，请检查名字！")
# 防退出，按回车再关
input("按回车键退出程序...")
