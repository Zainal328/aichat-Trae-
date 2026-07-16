"""
Streamlit AI对话应用主程序
仿Spring Letter简约侧边栏风格
"""

import streamlit as st
import time
from datetime import datetime
from utils.llm_client import llm_client
from utils.storage_utils import storage_manager

# 页面配置
st.set_page_config(
    page_title="AI对话助手",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 初始化会话状态
if 'current_session_id' not in st.session_state:
    st.session_state.current_session_id = storage_manager.get_current_session_id()

if 'messages' not in st.session_state:
    st.session_state.messages = []

# 固定使用DeepSeek模型
if 'current_model' not in st.session_state:
    st.session_state.current_model = "deepseek-chat"

# 固定LLM参数（DeepSeek模型不需要调节）
if 'temperature' not in st.session_state:
    st.session_state.temperature = 0.7  # 固定值

if 'max_tokens' not in st.session_state:
    st.session_state.max_tokens = 2000  # 固定值

if 'system_prompt' not in st.session_state:
    st.session_state.system_prompt = "你是一个有用的AI助手，请友好地回答用户的问题。"

if 'character_name' not in st.session_state:
    st.session_state.character_name = "默认助手"


def load_current_session():
    """加载当前会话"""
    if st.session_state.current_session_id:
        session = storage_manager.get_session(st.session_state.current_session_id)
        if session:
            st.session_state.messages = session.get("messages", [])
        else:
            st.session_state.messages = []
    else:
        st.session_state.messages = []


def save_message(role: str, content: str):
    """保存消息到当前会话"""
    if st.session_state.current_session_id:
        storage_manager.add_message(st.session_state.current_session_id, role, content)


def stream_response(messages: list) -> str:
    """流式获取AI响应"""
    response_placeholder = st.empty()
    full_response = ""
    
    try:
        for chunk in llm_client.stream_chat(
            messages=messages,
            model=st.session_state.current_model,
            temperature=st.session_state.temperature,
            max_tokens=st.session_state.max_tokens,
            system_prompt=st.session_state.system_prompt
        ):
            full_response += chunk
            response_placeholder.markdown(full_response + "▌")
        
        response_placeholder.markdown(full_response)
        return full_response
        
    except Exception as e:
        response_placeholder.error(f"发生错误: {str(e)}")
        return ""


# 侧边栏
with st.sidebar:
    # 当前智能体状态显示
    st.markdown("### 🤖 当前智能体")
    st.success(f"**{st.session_state.character_name}**")
    with st.expander("查看系统提示词", expanded=False):
        st.caption(st.session_state.system_prompt)
    
    st.divider()
    
    st.markdown("### ⚙️ 智能体配置")
    
    # 角色名称输入
    character_name = st.text_input(
        "角色名称",
        value=st.session_state.character_name,
        placeholder="输入AI角色名称",
        help="给AI助手设置一个名称"
    )
    if character_name != st.session_state.character_name:
        st.session_state.character_name = character_name
    
    # 系统提示词编辑
    system_prompt = st.text_area(
        "系统提示词",
        value=st.session_state.system_prompt,
        height=120,
        placeholder="设置AI助手的系统提示词...",
        help="定义AI助手的行为和角色特征"
    )
    if system_prompt != st.session_state.system_prompt:
        st.session_state.system_prompt = system_prompt
    
    # 提示词模板操作
    st.markdown("### 💾 智能体模板")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("➕ 创建智能体", use_container_width=True):
            st.session_state.show_create_agent_dialog = True
    
    with col2:
        if st.button("🔄 恢复默认", use_container_width=True):
            st.session_state.character_name = "默认助手"
            st.session_state.system_prompt = "你是一个有用的AI助手，请友好地回答用户的问题。"
            st.success("✅ 已恢复默认智能体")
            time.sleep(1)
            st.rerun()
    
    # 加载已保存的智能体（弹窗模式）
    if st.button("📋 选择智能体", use_container_width=True):
        templates = storage_manager.get_prompt_templates()
        if templates:
            st.session_state.show_select_agent_dialog = True
        else:
            st.info("暂无保存的智能体模板")
    
    # 创建智能体弹窗
    if st.session_state.get('show_create_agent_dialog', False):
        @st.dialog("创建新智能体")
        def create_agent_dialog():
            st.write("请设置新智能体的名称和系统提示词")
            
            agent_name = st.text_input(
                "智能体名称",
                placeholder="输入智能体名称",
                help="给智能体设置一个易于识别的名称"
            )
            
            system_prompt = st.text_area(
                "系统提示词",
                height=150,
                placeholder="设置智能体的系统提示词，定义其行为和角色特征...",
                help="系统提示词将定义智能体的行为方式"
            )
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("💾 保存", type="primary", use_container_width=True):
                    if agent_name.strip() and system_prompt.strip():
                        template_id = f"template_{int(time.time())}"
                        if storage_manager.save_prompt_template(template_id, agent_name.strip(), system_prompt.strip()):
                            st.success(f"✅ 智能体 '{agent_name}' 创建成功！")
                            st.session_state.show_create_agent_dialog = False
                            time.sleep(1)
                            st.rerun()
                        else:
                            st.error("保存失败，请重试")
                    else:
                        st.warning("请填写完整的智能体名称和系统提示词")
            
            with col2:
                if st.button("❌ 取消", use_container_width=True):
                    st.session_state.show_create_agent_dialog = False
                    st.rerun()
        
        create_agent_dialog()
    
    # 选择智能体弹窗
    if st.session_state.get('show_select_agent_dialog', False):
        @st.dialog("选择智能体")
        def select_agent_dialog():
            templates = storage_manager.get_prompt_templates()
            
            if templates:
                st.write("选择一个智能体应用到当前对话")
                
                # 为每个模板创建选择卡片
                for template_id, template_data in templates.items():
                    with st.container():
                        col1, col2 = st.columns([3, 1])
                        
                        with col1:
                            st.markdown(f"**{template_data['name']}**")
                            # 显示提示词预览
                            preview = template_data['system_prompt'][:80] + "..." if len(template_data['system_prompt']) > 80 else template_data['system_prompt']
                            st.caption(preview)
                        
                        with col2:
                            if st.button("应用", key=f"apply_agent_{template_id}"):
                                st.session_state.character_name = template_data['name']
                                st.session_state.system_prompt = template_data['system_prompt']
                                st.session_state.show_select_agent_dialog = False
                                st.success(f"✅ 已应用智能体: {template_data['name']}")
                                time.sleep(1)
                                st.rerun()
                        
                        # 默认模板不显示删除按钮
                        if template_id != "default":
                            if st.button("🗑️ 删除", key=f"delete_agent_{template_id}", help=f"删除智能体 '{template_data['name']}'"):
                                # 先关闭选择弹窗，再打开删除确认弹窗
                                st.session_state.show_select_agent_dialog = False
                                st.session_state[f"show_delete_agent_dialog_{template_id}"] = True
                                st.rerun()
                        
                        st.divider()
            
            else:
                st.info("暂无保存的智能体模板")
            
            if st.button("🔙 返回", key="cancel_select_agent"):
                st.session_state.show_select_agent_dialog = False
                st.rerun()
        
        select_agent_dialog()
    
    # 独立的删除智能体确认弹窗（在选择智能体弹窗外部）
    templates = storage_manager.get_prompt_templates()
    if templates:
        for template_id, template_data in templates.items():
            delete_dialog_key = f"show_delete_agent_dialog_{template_id}"
            if st.session_state.get(delete_dialog_key, False):
                @st.dialog(f"确认删除智能体 '{template_data['name']}'？")
                def delete_agent_dialog():
                    st.warning("⚠️ 此操作不可恢复！")
                    col1, col2 = st.columns(2)
                    with col1:
                        if st.button("🗑️ 确认删除", type="primary", use_container_width=True):
                            storage_manager.delete_prompt_template(template_id)
                            st.success(f"✅ 已删除智能体: {template_data['name']}")
                            st.session_state[delete_dialog_key] = False
                            # 删除后返回智能体选择列表
                            st.session_state.show_select_agent_dialog = True
                            time.sleep(1)
                            st.rerun()
                    with col2:
                        if st.button("❌ 取消", use_container_width=True):
                            st.session_state[delete_dialog_key] = False
                            # 取消删除后也返回智能体选择列表
                            st.session_state.show_select_agent_dialog = True
                            st.rerun()
                delete_agent_dialog()
    
    st.divider()
    
    # 模型信息（只显示，不可调节）
    st.markdown("### 🤖 模型信息")
    st.info(f"当前模型: **DeepSeek** ({st.session_state.current_model})")
    st.caption("使用DeepSeek API，参数已优化配置")
    
    st.divider()
    
    # 会话管理
    st.markdown("### 💬 会话管理")
    
    # 新建对话
    if st.button("➕ 新建对话", use_container_width=True):
        session_id = storage_manager.create_session()
        st.session_state.current_session_id = session_id
        st.session_state.messages = []
        st.rerun()
    
    # 历史会话列表
    conversations = storage_manager.get_conversations()
    sessions = conversations.get("sessions", {})
    
    if sessions:
        st.markdown("#### 历史会话")
        
        # 获取会话列表，按更新时间排序
        session_list = []
        for session_id, session_data in sessions.items():
            session_list.append({
                "id": session_id,
                "name": session_data.get("name", "未命名对话"),
                "updated_at": session_data.get("updated_at", ""),
                "message_count": len(session_data.get("messages", []))
            })
        
        # 按更新时间降序排序
        session_list.sort(key=lambda x: x["updated_at"], reverse=True)
        
        # 显示会话列表
        for session in session_list:
            col1, col2, col3 = st.columns([4, 1, 1])
            
            with col1:
                if st.button(
                    f"📝 {session['name']}",
                    key=f"session_{session['id']}",
                    help=f"消息数: {session['message_count']}",
                    use_container_width=True
                ):
                    st.session_state.current_session_id = session["id"]
                    load_current_session()
                    st.rerun()
            
            with col2:
                if st.button("✏️", key=f"rename_{session['id']}", help="重命名会话"):
                    st.session_state[f"renaming_{session['id']}"] = True
                    st.rerun()
            
            with col3:
                if st.button("🗑️", key=f"delete_session_btn_{session['id']}", help="删除会话"):
                    st.session_state[f"show_delete_session_dialog_{session['id']}"] = True
                    st.rerun()
            
            # 删除会话弹窗
            dialog_key = f"show_delete_session_dialog_{session['id']}"
            if st.session_state.get(dialog_key, False):
                @st.dialog(f"确认删除会话 '{session['name']}'？")
                def delete_session_dialog():
                    st.warning("⚠️ 此操作不可恢复！")
                    col1, col2 = st.columns(2)
                    with col1:
                        if st.button("🗑️ 确认删除", type="primary", use_container_width=True):
                            storage_manager.delete_session(session["id"])
                            if st.session_state.current_session_id == session["id"]:
                                st.session_state.current_session_id = None
                                st.session_state.messages = []
                            st.success(f"✅ 已删除会话: {session['name']}")
                            st.session_state[dialog_key] = False
                            time.sleep(1)
                            st.rerun()
                    with col2:
                        if st.button("❌ 取消", use_container_width=True):
                            st.session_state[dialog_key] = False
                            st.rerun()
                delete_session_dialog()
            
            # 重命名输入框
            if st.session_state.get(f"renaming_{session['id']}", False):
                new_name = st.text_input(
                    "新名称",
                    value=session['name'],
                    key=f"rename_input_{session['id']}"
                )
                col_save, col_cancel = st.columns(2)
                with col_save:
                    if st.button("保存", key=f"save_rename_{session['id']}"):
                        if new_name.strip():
                            storage_manager.rename_session(session['id'], new_name.strip())
                            st.session_state[f"renaming_{session['id']}"] = False
                            st.rerun()
                with col_cancel:
                    if st.button("取消", key=f"cancel_rename_{session['id']}"):
                        st.session_state[f"renaming_{session['id']}"] = False
                        st.rerun()
    
    # 清空全部会话按钮
    if st.button("🗑️ 清空全部会话", use_container_width=True):
        st.session_state.show_clear_all_dialog = True

if st.session_state.get('show_clear_all_dialog', False):
    @st.dialog("确认清空全部会话？")
    def clear_all_dialog():
        st.warning("⚠️ 此操作不可恢复！将删除所有会话记录。")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🗑️ 确认清空", type="primary", use_container_width=True):
                storage_manager.clear_all_sessions()
                st.session_state.current_session_id = None
                st.session_state.messages = []
                st.success("✅ 所有会话已清空！")
                st.session_state.show_clear_all_dialog = False
                time.sleep(1)
                st.rerun()
        with col2:
            if st.button("❌ 取消", use_container_width=True):
                st.session_state.show_clear_all_dialog = False
                st.rerun()
    clear_all_dialog()


    
    st.divider()
    
    # 主题和缓存管理
    st.markdown("### 🎨 设置")
    
    # 主题切换
    theme = st.radio(
        "主题模式",
        options=["浅色", "深色"],
        index=0,
        horizontal=True
    )
    
    # 一键清除本地缓存
    if st.button("🧹 清除缓存", use_container_width=True, type="secondary"):
        st.session_state.show_clear_cache_dialog = True

if st.session_state.get('show_clear_cache_dialog', False):
    @st.dialog("确认清除所有数据？")
    def clear_cache_dialog():
        st.warning("⚠️ 此操作不可恢复！将删除所有对话和智能体模板。")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🗑️ 确认清除", type="primary", use_container_width=True):
                # 清除存储数据
                storage_manager.clear_all_data()
                # 重置会话状态
                st.session_state.current_session_id = None
                st.session_state.messages = []
                st.session_state.character_name = "默认助手"
                st.session_state.system_prompt = "你是一个有用的AI助手，请友好地回答用户的问题。"
                # 清除所有状态
                for key in list(st.session_state.keys()):
                    if key.startswith(("renaming_", "deleting_", "show_")):
                        del st.session_state[key]
                
                st.success("✅ 所有数据已清除！")
                st.balloons()
                st.session_state.show_clear_cache_dialog = False
                time.sleep(2)
                st.rerun()
        with col2:
            if st.button("❌ 取消", use_container_width=True):
                st.session_state.show_clear_cache_dialog = False
                st.rerun()
    clear_cache_dialog()


# 主页面
st.markdown("## 💬 AI对话助手")

# 加载当前会话
load_current_session()

# 显示当前智能体和会话信息
col1, col2 = st.columns([2, 1])
with col1:
    if st.session_state.current_session_id:
        current_session = storage_manager.get_session(st.session_state.current_session_id)
        if current_session:
            st.info(f"📝 **{current_session.get('name', '未命名对话')}** | 🤖 **{st.session_state.character_name}**")
    else:
        st.warning("暂无活跃会话，请在侧边栏新建对话")

with col2:
    if st.session_state.current_session_id:
        if st.button("✏️ 重命名当前对话", key="rename_current"):
            st.session_state.renaming_current = True

# 当前对话重命名
if st.session_state.get('renaming_current', False) and st.session_state.current_session_id:
    current_session = storage_manager.get_session(st.session_state.current_session_id)
    if current_session:
        new_name = st.text_input(
            "新对话名称",
            value=current_session.get('name', '未命名对话'),
            key="current_rename_input"
        )
        col_save, col_cancel = st.columns(2)
        with col_save:
            if st.button("保存", key="save_current_rename"):
                if new_name.strip():
                    storage_manager.rename_session(st.session_state.current_session_id, new_name.strip())
                    st.session_state.renaming_current = False
                    st.success("✅ 对话名称已更新！")
                    time.sleep(1)
                    st.rerun()
        with col_cancel:
            if st.button("取消", key="cancel_current_rename"):
                st.session_state.renaming_current = False
                st.rerun()

# 对话显示区域
message_container = st.container()

with message_container:
    # 显示历史消息
    for message in st.session_state.messages:
        if message["role"] == "user":
            with st.chat_message("user"):
                st.write(message["content"])
        elif message["role"] == "assistant":
            with st.chat_message("assistant"):
                st.write(message["content"])

# 用户输入区域
if st.session_state.current_session_id:
    if prompt := st.chat_input("输入您的问题..."):
        # 添加用户消息
        st.session_state.messages.append({"role": "user", "content": prompt})
        save_message("user", prompt)
        
        # 显示用户消息
        with message_container:
            with st.chat_message("user"):
                st.write(prompt)
        
        # 获取AI响应
        with message_container:
            with st.chat_message("assistant"):
                with st.spinner("AI正在思考..."):
                    response = stream_response(st.session_state.messages)
        
        # 保存AI响应
        if response:
            st.session_state.messages.append({"role": "assistant", "content": response})
            save_message("assistant", response)
        
        # 重新加载以更新显示
        st.rerun()
else:
    st.chat_input("请先新建对话", disabled=True)

# 页脚
st.divider()
st.markdown("""
<div style='text-align: center; color: #888; font-size: 12px;'>
    基于Streamlit开发的AI对话助手 | 支持OpenAI和Ollama
</div>
""", unsafe_allow_html=True)