from flask import (
    redirect,
    render_template,
    request,
    url_for
)

from extensions import db
from models import (
    DecisionFeedback,
    IntelligenceResult
)
from services.decision_feedback_service import (
    save_decision_feedback
)
from services.decision_support import (
    build_decision_support
)


def register_decision_support_routes(app):

    @app.route(
        "/decision-support",
        methods=["GET"]
    )
    def decision_support_latest():

        latest_result = (
            db.session.execute(
                db.select(
                    IntelligenceResult
                )
                .order_by(
                    IntelligenceResult
                    .generated_at
                    .desc(),
                    IntelligenceResult
                    .id
                    .desc()
                )
                .limit(1)
            )
            .scalars()
            .first()
        )

        if latest_result is None:

            return render_template(
                "decision_support.html",
                decision=None,
                intelligence_result=None,
                feedback_records=[],
                error=(
                    "No generated intelligence "
                    "is available yet. Generate "
                    "an intelligence result before "
                    "using Decision Support."
                ),
                save_error=None,
                saved=False,
                saved_feedback_id=None
            )

        return redirect(
            url_for(
                "decision_support_page",
                result_id=latest_result.id
            )
        )


    @app.route(
        "/decision-support/<int:result_id>",
        methods=[
            "GET",
            "POST"
        ]
    )
    def decision_support_page(
        result_id
    ):

        intelligence_result = (
            db.session.get(
                IntelligenceResult,
                result_id
            )
        )

        if intelligence_result is None:

            return render_template(
                "decision_support.html",
                decision=None,
                intelligence_result=None,
                feedback_records=[],
                error=(
                    "The requested intelligence "
                    "result could not be found."
                ),
                save_error=None,
                saved=False,
                saved_feedback_id=None
            ), 404

        decision_result = (
            build_decision_support(
                intelligence_result
            )
        )

        if not decision_result[
            "success"
        ]:

            return render_template(
                "decision_support.html",
                decision=None,
                intelligence_result=(
                    intelligence_result
                ),
                feedback_records=[],
                error=(
                    decision_result[
                        "error"
                    ]
                ),
                save_error=None,
                saved=False,
                saved_feedback_id=None
            )

        decision = (
            decision_result[
                "data"
            ]
        )

        save_error = None

        # -------------------------------------
        # Save human decision + feedback
        # -------------------------------------

        if request.method == "POST":

            decision_action = (
                request.form.get(
                    "decision_action",
                    ""
                )
                .strip()
                .lower()
            )

            selected_option = (
                request.form.get(
                    "selected_option",
                    ""
                )
                .strip()
            )

            usefulness_rating = (
                request.form.get(
                    "usefulness_rating",
                    ""
                )
                .strip()
            )

            feedback_text = (
                request.form.get(
                    "feedback_text",
                    ""
                )
                .strip()
            )

            # ---------------------------------
            # Protect alternative selection
            # ---------------------------------

            valid_alternatives = {
                option["label"]
                for option
                in decision[
                    "alternatives"
                ]
            }

            if (
                decision_action
                == "alternative"
                and selected_option
                not in valid_alternatives
            ):

                save_error = (
                    "Choose one of the "
                    "available alternatives."
                )

            else:

                save_result = (
                    save_decision_feedback(
                        intelligence_result_id=(
                            result_id
                        ),
                        decision_action=(
                            decision_action
                        ),
                        selected_option=(
                            selected_option
                        ),
                        usefulness_rating=(
                            usefulness_rating
                        ),
                        feedback_text=(
                            feedback_text
                        )
                    )
                )

                if save_result[
                    "success"
                ]:

                    return redirect(
                        url_for(
                            "decision_support_page",
                            result_id=(
                                result_id
                            ),
                            saved=1,
                            feedback_id=(
                                save_result[
                                    "record"
                                ].id
                            )
                        )
                    )

                save_error = (
                    save_result[
                        "error"
                    ]
                )

        # -------------------------------------
        # Existing decision telemetry
        # -------------------------------------

        feedback_records = (
            db.session.execute(
                db.select(
                    DecisionFeedback
                )
                .where(
                    DecisionFeedback
                    .intelligence_result_id
                    == result_id
                )
                .order_by(
                    DecisionFeedback
                    .decided_at
                    .desc(),
                    DecisionFeedback
                    .id
                    .desc()
                )
            )
            .scalars()
            .all()
        )

        saved = (
            request.args.get(
                "saved"
            )
            == "1"
        )

        saved_feedback_id = (
            request.args.get(
                "feedback_id"
            )
        )

        return render_template(
            "decision_support.html",
            decision=decision,
            intelligence_result=(
                intelligence_result
            ),
            feedback_records=(
                feedback_records
            ),
            error=None,
            save_error=(
                save_error
            ),
            saved=saved,
            saved_feedback_id=(
                saved_feedback_id
            )
        )