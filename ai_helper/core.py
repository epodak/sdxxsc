import os
from typing import Dict, Any, Optional
from openai import OpenAI
import json
from .schemas import ProductAIResponse, ProductDescription, PlatformOptimization
from instructor import OpenAISchema

class AIHelper:
    def __init__(self, api_key: Optional[str] = None):
        """初始化AI助手
        
        Args:
            api_key: OpenAI API密钥，如果不提供则从环境变量获取
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API密钥未设置")
        self.client = OpenAI(api_key=self.api_key)
    
    def simple_generate(self, prompt: str) -> str:
        """
        使用OpenAI基于给定提示生成内容。
        Args:
            prompt: 发送给AI的提示。
        Returns:
            str: AI生成的内容，预期为JSON字符串。
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "你是一个AI助手，帮助为产品字段生成内容。请按照要求的JSON格式回复。"},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
            )
            generated_text = response.choices[0].message.content
            if generated_text is None:
                return json.dumps({"error": "AI未返回任何内容"})
            return generated_text
        except Exception as e:
            error_message = {"error": f"OpenAI API调用失败: {str(e)}"}
            return json.dumps(error_message)
    
    def generate_product_description(
        self,
        product_type: str,
        product_name: str,
        keywords: list,
        category: str,
        target_audience: str,
        special_features: list
    ) -> ProductAIResponse:
        """生成产品描述
        
        Args:
            product_type: 产品类型
            product_name: 产品名称
            keywords: 关键词列表
            category: 产品类目
            target_audience: 目标受众
            special_features: 特色功能列表
            
        Returns:
            ProductAIResponse: AI生成的响应
        """
        try:
            # TODO: 实现OpenAI调用逻辑
            # 这里是示例返回
            return ProductAIResponse(
                success=True,
                description=ProductDescription(
                    description="这是一个示例产品描述",
                    selling_points=["卖点1", "卖点2"],
                    title_suggestions=["标题建议1", "标题建议2"]
                )
            )
        except Exception as e:
            return ProductAIResponse(
                success=False,
                error=str(e)
            )
    
    def optimize_product_fields(
        self,
        product_data: Dict[str, Any],
        target_platform: str
    ) -> ProductAIResponse:
        """优化产品信息以适应特定平台
        
        Args:
            product_data: 产品数据字典
            target_platform: 目标平台
            
        Returns:
            ProductAIResponse: AI优化的响应
        """
        try:
            # TODO: 实现OpenAI调用逻辑
            # 这里是示例返回
            return ProductAIResponse(
                success=True,
                optimization=PlatformOptimization(
                    optimized_title="优化后的标题",
                    optimized_description="优化后的描述",
                    recommended_keywords=["关键词1", "关键词2"],
                    platform_suggestions="平台特定建议"
                )
            )
        except Exception as e:
            return ProductAIResponse(
                success=False,
                error=str(e)
            )
    
    def generate_field(self, data: dict, field_name: str) -> str:
        """通用字段AI生成
        Args:
            data: 已有字段数据dict
            field_name: 需要生成的字段名
        Returns:
            str: AI生成的字段内容
        """
        prompt = (
            f"已有信息: {json.dumps(data, ensure_ascii=False)}\n"
            f"请根据这些信息，生成 {{{field_name}}} 字段，返回格式: {{\"{field_name}\": \"xxx\"}}"
        )
        
        try:
            result_str = self.simple_generate(prompt)
            res_json = json.loads(result_str)
            
            if "error" in res_json:
                return f"AI生成失败: {res_json['error']}"

            generated_value = res_json.get(field_name)
            if generated_value is None:
                return f"AI生成失败: AI未在返回内容中找到'{field_name}'字段。返回内容: {result_str}"
            return generated_value
        except json.JSONDecodeError:
            return f"AI生成失败: 无法解析AI返回的内容。收到的内容: {result_str}"
        except Exception as e:
            return f"AI生成失败: 发生未知错误: {str(e)}" 