import os
from dataclasses import dataclass, field
from typing import Dict, Optional


@dataclass(frozen=True)
class NetworkConfig:
    name: str
    chain_id: int
    rpc_url: str
    currency_symbol: str = "ETH"
    block_explorer: str = ""


DEFAULT_NETWORKS: Dict[str, NetworkConfig] = {
    "mainnet": NetworkConfig(
        name="Ethereum Mainnet",
        chain_id=1,
        rpc_url="https://eth.llamarpc.com",
        currency_symbol="ETH",
        block_explorer="https://etherscan.io",
    ),
    "polygon": NetworkConfig(
        name="Polygon Mainnet",
        chain_id=137,
        rpc_url="https://polygon-rpc.com",
        currency_symbol="MATIC",
        block_explorer="https://polygonscan.com",
    ),
    "arbitrum": NetworkConfig(
        name="Arbitrum One",
        chain_id=42161,
        rpc_url="https://arb1.arbitrum.io/rpc",
        currency_symbol="ETH",
        block_explorer="https://arbiscan.io",
    ),
}


@dataclass
class WalletConfig:
    default_network: str = "mainnet"
    derivation_path: str = "m/44'/60'/0'/0/0"
    gas_limit_default: int = 21000
    max_fee_per_gas_gwei: float = 50.0
    max_priority_fee_gwei: float = 1.5
    networks: Dict[str, NetworkConfig] = field(default_factory=lambda: DEFAULT_NETWORKS.copy())

    def get_network(self, name: Optional[str] = None) -> NetworkConfig:
        target = name or self.default_network
        if target not in self.networks:
            raise KeyError(f"Unsupported network: '{target}'")
        return self.networks[target]

    @classmethod
    def from_env(cls) -> "WalletConfig":
        rpc_override = os.getenv("WALLET_RPC_URL")
        network_name = os.getenv("WALLET_NETWORK", "mainnet")
        config = cls(default_network=network_name)
        if rpc_override and network_name in config.networks:
            net = config.networks[network_name]
            config.networks[network_name] = NetworkConfig(
                name=net.name,
                chain_id=net.chain_id,
                rpc_url=rpc_override,
                currency_symbol=net.currency_symbol,
                block_explorer=net.block_explorer,
            )
        return config
