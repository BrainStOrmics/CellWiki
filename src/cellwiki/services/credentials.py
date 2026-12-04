# =============================================================================
# 凭据适配器 —— 打包桌面应用所需的操作系统凭据管理
# =============================================================================

"""Operating-system credential adapter used by packaged desktop settings."""

from __future__ import annotations

import hashlib
import re
from pathlib import Path


# ---------------------------------------------------------------------------
# CredentialStore —— 凭据存储适配器
# 将项目提供商的密钥存储在宿主机的凭据保管库（如 macOS Keychain、
# Windows Credential Manager）中。keyring 后端在最小化系统上可能不可用，
# 调用者收到布尔结果后可以显式回退到开发 .env 适配器。
# 账户名使用项目路径的 SHA256 哈希，确保不同项目使用不同的凭据条目；
# entry 参数支持同一项目下的多条目（如逐供应商密钥）。
# ---------------------------------------------------------------------------
class CredentialStore:
    """Store one project provider secret in the host credential vault.

    Keyring backends can be unavailable on minimal systems. Callers receive a
    boolean result and may fall back to the development `.env` adapter explicitly.
    """

    # 服务名称，用于在操作系统的凭据管理器中标识条目
    service_name = "org.brainstormics.cellwiki"

    def __init__(
        self,
        project_root: Path | None = None,
        *,
        entry: str = "openai",
        global_scope: bool = False,
    ):
        safe_entry = re.sub(r"[^a-z0-9._-]", "-", entry.strip().lower())[:64] or "openai"
        if global_scope or project_root is None:
            # 用户全局密钥：按条目名跨工作区共享，不再绑定单个工作区路径。
            self.account = f"global-{safe_entry}"
        else:
            # 遗留按项目路径哈希命名的条目（仅供一次性旧凭据迁移读取）。
            digest = hashlib.sha256(str(Path(project_root).resolve()).encode()).hexdigest()[:16]
            self.account = f"project-{digest}-{safe_entry}"

    @classmethod
    def for_global(cls, entry: str) -> "CredentialStore":
        """Build a user-global host keyring adapter keyed only by entry name."""
        return cls(None, entry=entry, global_scope=True)

    def get(self) -> str | None:
        """获取凭据；keyring 不可用时返回 None。"""
        try:
            import keyring

            return keyring.get_password(self.service_name, self.account)
        except Exception:
            return None

    def set(self, value: str) -> bool:
        """设置凭据；成功返回 True，失败返回 False。"""
        try:
            import keyring

            keyring.set_password(self.service_name, self.account, value)
            return True
        except Exception:
            return False

    # 删除凭据，成功返回 True，失败返回 False
    def delete(self) -> bool:
        try:
            import keyring
            from keyring.errors import PasswordDeleteError

            try:
                keyring.delete_password(self.service_name, self.account)
            except PasswordDeleteError:
                # 如果凭据不存在也视为成功
                pass
            return True
        except Exception:
            return False

