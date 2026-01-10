from abc import ABC, abstractmethod
from typing import Optional, List

from db_entities import ProductDB, UserDB


class ProductRepository(ABC):

    @abstractmethod
    def count(self) -> int:
        pass

    @abstractmethod
    def get_by_id(self, product_id: int) -> Optional[ProductDB]:
        pass

    @abstractmethod
    def add(self, product: ProductDB) -> ProductDB:
        pass

    @abstractmethod
    def add_all(self, products: List[ProductDB]) -> None:
        pass

    @abstractmethod
    def list_all(self):
        pass

    @abstractmethod
    def update(self, product_id: int, product: ProductDB) -> Optional[ProductDB]:
        pass

    @abstractmethod
    def delete(self, product_id: int) -> None:
        pass


class UserRepository(ABC):

    @abstractmethod
    def find_by_username(self, username: str) -> Optional[UserDB]:
        pass

    @abstractmethod
    def add(self, username: str, hashed_password: str) -> Optional[UserDB]:
        pass

    @abstractmethod
    def count(self) -> int:
        pass