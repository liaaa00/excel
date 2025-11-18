import re
from decimal import Decimal
from loguru import logger
from app.types import FieldType
from .core import BasicCellParserPlugin
from .types import NumberCellValue, NumberWriteValue, NumberParsedValue

# JavaScript安全整数的最大值（2^53 - 1）
# 超过这个值会导致精度丢失，但为了能导入数据，我们仍然会强制转换
MAX_SAFE_INTEGER = 9007199254740991
MIN_SAFE_INTEGER = -9007199254740991


def parse_number_str(value: str):
    """Parse number str

    Example:
        1.23 => 1.23
        -1.23 => -1.23
        1.23% => 0.0123
        -1.23% => -0.0123
        1.23g => 1.23
        -1.23g => -1.23
        1,234 => 1234
        -1,234 => -1234
        1,234.56 => 1234.56
        1,146 => 1146
        1,234,567.89 => 1234567.89
        420123199001011234 => 4.201231990010112e+17 (强制转为数字，会丢失精度)
    """
    try:
        logger.info(f"尝试解析数字字符串: '{value}' (类型: {type(value).__name__})")

        # 先清理字符串：移除所有千位分隔符（逗号）和空格
        cleaned_value = str(value).replace(",", "").replace(" ", "").strip()
        logger.info(f"清理后的值: '{cleaned_value}'")

        # 匹配标准数字格式（包括小数和负数）
        standard_match = re.match(r"^-?\d+\.?\d*$", cleaned_value)
        # 匹配百分比格式
        percent_match = re.match(r"^-?\d+\.?\d*%$", cleaned_value)

        if percent_match:
            # 处理百分比
            num_value = float(Decimal(cleaned_value[:-1]) / Decimal("100"))
            logger.info(f"✅ 百分比转换成功: {num_value}")
            return num_value

        if standard_match:
            # 处理标准数字
            num_value = float(Decimal(cleaned_value))
            logger.info(f"✅ 标准数字转换成功: {num_value}")
            return num_value

        logger.warning(f"❌ 无法识别的数字格式: '{value}'")
        return None

    except Exception as e:
        logger.error(f"❌ 解析数字时发生异常: {e}, 输入值: '{value}'")
        return None


class NumberCellParserPlugin(
    BasicCellParserPlugin[
        NumberCellValue | list[NumberCellValue], NumberParsedValue, NumberWriteValue
    ]
):
    """Number cell value translator

    注意：对于超长数字（如18位身份证号），由于JavaScript精度限制，
    会发生精度丢失。建议将这类字段在飞书中设置为"文本"类型。
    但为了保证数据能导入，这里会强制转换为数字。
    """

    field_type = [FieldType.Number]

    def parse_base_value(
        self,
        value,
        context,
        field=None,
    ):
        """Parse base cell value"""
        if isinstance(value, list):
            return value[0]
        if isinstance(value, (int, float)):
            # 直接返回数字，即使可能超出安全范围
            # 飞书的数字字段只接受数字类型
            return value
        return None

    def parse_data_value(self, value, context, field):
        """Parse data cell value from Excel

        从Excel导入数据时，强制转换为数字，确保能导入到飞书的数字字段。
        注意：超长数字会丢失精度。
        """
        logger.info(f"parse_data_value 收到的值: {value!r} (类型: {type(value).__name__})")

        # 先检查是否已经是数字类型
        if isinstance(value, (int, float)):
            logger.info(f"✅ 值已经是数字类型: {value}")
            return value

        # 如果是字符串，尝试解析
        if isinstance(value, str):
            logger.info(f"值是字符串类型，开始解析...")
            parsed = parse_number_str(value)
            if parsed is not None:
                logger.info(f"✅ 字符串解析成功: {parsed}")
            else:
                logger.error(f"❌ 字符串解析失败: '{value}'")
            return parsed

        logger.warning(f"❌ 不支持的值类型: {type(value).__name__}, 值: {value!r}")
        return None

    def to_write_value(self, value, context, field):
        """Convert to write value

        写入飞书时，确保是数字类型（飞书数字字段不接受字符串）
        """
        logger.info(f"to_write_value 收到的值: {value!r} (类型: {type(value).__name__})")

        if isinstance(value, str):
            # 如果是字符串，尝试转换为数字
            try:
                # 检查是否是纯数字字符串
                cleaned = value.replace('.', '', 1).replace('-', '', 1).replace('+', '', 1)
                if cleaned.isdigit():
                    result = float(value)
                    logger.info(f"✅ 字符串转数字成功: {result}")
                    return result
                else:
                    logger.warning(f"❌ 字符串不是纯数字: '{value}'")
                    return None
            except Exception as e:
                logger.error(f"❌ 字符串转数字失败: {e}, 值: '{value}'")
                return None

        if isinstance(value, (int, float)):
            logger.info(f"✅ 值已经是数字: {value}")
            return value

        logger.warning(f"❌ 不支持的值类型: {type(value).__name__}")
        return value
