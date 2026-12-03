from datetime import datetime

from extensions import db


class DecisionFeedback(db.Model):
    __tablename__ = "decision_feedback"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    intelligence_result_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "intelligence_results.id"
        ),
        nullable=False,
        index=True
    )

    recommendation_shown = db.Column(
        db.String(50),
        nullable=False
    )

    confidence_shown = db.Column(
        db.String(20),
        nullable=False
    )

    decision_action = db.Column(
        db.String(50),
        nullable=False
    )

    selected_option = db.Column(
        db.String(100),
        nullable=True
    )

    usefulness_rating = db.Column(
        db.Integer,
        nullable=True
    )

    feedback_text = db.Column(
        db.Text,
        nullable=True
    )

    decided_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )

    intelligence_result = db.relationship(
        "IntelligenceResult",
        backref=db.backref(
            "decision_feedback",
            lazy=True
        )
    )

    def __repr__(self):
        return (
            f"<DecisionFeedback "
            f"id={self.id} "
            f"intelligence_result_id="
            f"{self.intelligence_result_id} "
            f"decision_action="
            f"{self.decision_action}>"
        )