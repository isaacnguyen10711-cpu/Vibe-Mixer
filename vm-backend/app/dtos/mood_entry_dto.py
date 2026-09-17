from sqlmodel import SQLModel, Field
from enum import StrEnum
    

class MusicMarket(StrEnum):
    ANY = "any"
    USUK = "usuk"
    VPOP = "vpop"
    KPOP = "kpop"

class Genre(StrEnum):
    ANY = "any"
    POP = "pop"
    RNB = "rnb"
    HIPHOP = "hiphop"
    INDIE = "indie"
    JAZZ = "jazz"
    COUNTRY = "country"
    

class MoodEntryRequest(SQLModel):
    happy: int = Field(default=1, ge=1, le=5)
    energetic: int = Field(default=1, ge=1, le=5)
    calm: int = Field(default=1, ge=1, le=5)
    anxious: int = Field(default=1, ge=1, le=5)
    sad: int = Field(default=1, ge=1, le=5)
    angry: int = Field(default=1, ge=1, le=5)
    music_market: MusicMarket = MusicMarket.ANY
    genre: Genre = Genre.ANY
