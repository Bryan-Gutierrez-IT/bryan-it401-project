from sqlalchemy.exc import SQLAlchemyError

from extensions import db
from models import (
    DecisionFeedback,
    IntelligenceResult
)


VALID_ACTIONS = {
    "accept",
    "reject",
    "alternative"
}


def save_decision_feedback(
    intelligence_result_id,
    decision_action,
    selected_option=None,
    usefulness_rating=None,
    feedback_text=None
):
    """
    Validate and persist one user's decision
    and optional feedback for an A5
    IntelligenceResult.
    """

    try:
        intelligence_result_id = int(
            intelligence_result_id
        )

    except (
        TypeError,
        ValueError
    ):

        return {
            "success": False,
            "error": (
                "The intelligence result ID "
                "is invalid."
            ),
            "record": None
        }

    intelligence_result = (
        db.session.get(
            IntelligenceResult,
            intelligence_result_id
        )
    )

    if intelligence_result is None:

        return {
            "success": False,
            "error": (
                "The intelligence result "
                "could not be found."
            ),
            "record": None
        }

    decision_action = (
        str(
            decision_action
            or ""
        )
        .strip()
        .lower()
    )

    if (
        decision_action
        not in VALID_ACTIONS
    ):

        return {
            "success": False,
            "error": (
                "Choose whether to accept, "
                "reject, or select an "
                "alternative."
            ),
            "record": None
        }

    selected_option = (
        str(
            selected_option
            or ""
        )
        .strip()
    )

    if (
        decision_action
        == "accept"
    ):

        selected_option = (
            intelligence_result
            .recommendation
        )

    elif (
        decision_action
        == "reject"
    ):

        selected_option = (
            "REJECTED"
        )

    elif (
        decision_action
        == "alternative"
        and not selected_option
    ):

        return {
            "success": False,
            "error": (
                "Select an alternative "
                "before saving the decision."
            ),
            "record": None
        }

    rating = None

    if usefulness_rating not in (
        None,
        ""
    ):

        try:

            rating = int(
                usefulness_rating
            )

        except (
            TypeError,
            ValueError
        ):

            return {
                "success": False,
                "error": (
                    "Usefulness rating must "
                    "be a number from 1 to 5."
                ),
                "record": None
            }

        if rating < 1 or rating > 5:

            return {
                "success": False,
                "error": (
                    "Usefulness rating must "
                    "be between 1 and 5."
                ),
                "record": None
            }

    feedback_text = (
        str(
            feedback_text
            or ""
        )
        .strip()
    )

    if len(feedback_text) > 1000:

        return {
            "success": False,
            "error": (
                "Feedback must be 1000 "
                "characters or fewer."
            ),
            "record": None
        }

    try:

        record = DecisionFeedback(
            intelligence_result_id=(
                intelligence_result.id
            ),
            recommendation_shown=(
                intelligence_result
                .recommendation
            ),
            confidence_shown=(
                intelligence_result
                .confidence
            ),
            decision_action=(
                decision_action
            ),
            selected_option=(
                selected_option
            ),
            usefulness_rating=(
                rating
            ),
            feedback_text=(
                feedback_text
                or None
            )
        )

        db.session.add(
            record
        )

        db.session.commit()

        return {
            "success": True,
            "error": None,
            "record": record
        }

    except SQLAlchemyError as exc:

        db.session.rollback()

        print(
            "Decision feedback "
            f"database error: {exc}"
        )

        return {
            "success": False,
            "error": (
                "The decision could not "
                "be saved."
            ),
            "record": None
        }