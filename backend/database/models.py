
"""
Persistent database models.
"""


from datetime import (
    datetime,
    timezone,
)


from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
)


from sqlalchemy.orm import (
    Mapped,
    mapped_column,
)


from backend.database.engine import (
    Base,
)


def utc_now():

    return datetime.now(
        timezone.utc
    )


class UserModel(Base):

    __tablename__ = "users"


    id: Mapped[int] = mapped_column(

        Integer,

        primary_key=True,

        autoincrement=True,

    )


    email: Mapped[str] = mapped_column(

        String(320),

        unique=True,

        index=True,

        nullable=False,

    )


    password_hash: Mapped[str] = mapped_column(

        Text,

        nullable=False,

    )


    is_premium: Mapped[bool] = mapped_column(

        Boolean,

        default=False,

        nullable=False,

    )


    monthly_calculations: Mapped[int] = mapped_column(

        Integer,

        default=0,

        nullable=False,

    )


    created_at: Mapped[datetime] = mapped_column(

        DateTime(timezone=True),

        default=utc_now,

        nullable=False,

    )


class CalculationHistoryModel(Base):

    __tablename__ = "calculation_history"


    id: Mapped[int] = mapped_column(

        Integer,

        primary_key=True,

        autoincrement=True,

    )


    user_id: Mapped[int] = mapped_column(

        Integer,

        ForeignKey(
            "users.id",
            ondelete="CASCADE",
        ),

        index=True,

        nullable=False,

    )


    calculator_id: Mapped[str] = mapped_column(

        String(200),

        index=True,

        nullable=False,

    )


    calculator_name: Mapped[str] = mapped_column(

        String(300),

        nullable=False,

    )


    category: Mapped[str] = mapped_column(

        String(200),

        nullable=False,

    )


    inputs_json: Mapped[str] = mapped_column(

        Text,

        nullable=False,

    )


    results_json: Mapped[str] = mapped_column(

        Text,

        nullable=False,

    )


    created_at: Mapped[datetime] = mapped_column(

        DateTime(timezone=True),

        default=utc_now,

        index=True,

        nullable=False,

    )


# Subscription metadata expected by the
# monetization layer:
#
# stripe_customer_id
# stripe_subscription_id
# subscription_price_id
# subscription_status
# subscription_started_at
