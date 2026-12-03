import json


VALID_RECOMMENDATIONS = {
    "KEEP",
    "UPGRADE",
    "REPLACE",
    "INVESTIGATE"
}

VALID_CONFIDENCE_LEVELS = {
    "high",
    "medium",
    "low"
}


def parse_json_list(value):
    """
    Safely decode a stored JSON list.
    """

    if not value:
        return []

    try:
        parsed = json.loads(value)

        if isinstance(parsed, list):
            return parsed

    except (
        json.JSONDecodeError,
        TypeError
    ):
        pass

    return []


def build_confidence_explanation(
    confidence,
    supporting_items,
    limitations
):
    """
    Explain confidence as evidence quality,
    not as a mathematical probability.
    """

    confidence = (
        str(confidence or "")
        .strip()
        .lower()
    )

    support_count = len(
        supporting_items
    )

    limitation_count = len(
        limitations
    )

    if confidence == "high":

        message = (
            "High confidence means the retrieved "
            "evidence provides clear and consistent "
            "signals for this recommendation."
        )

    elif confidence == "medium":

        message = (
            "Medium confidence means the retrieved "
            "evidence is useful, but some gaps or "
            "limitations remain."
        )

    else:

        message = (
            "Low confidence means the available "
            "evidence is limited, incomplete, or "
            "contains signals that require additional "
            "review."
        )

    detail = (
        f"The recommendation is supported by "
        f"{support_count} retrieved record"
    )

    if support_count != 1:
        detail += "s"

    detail += (
        f" and includes "
        f"{limitation_count} stated limitation"
    )

    if limitation_count != 1:
        detail += "s"

    detail += "."

    return {
        "level": confidence,
        "message": message,
        "detail": detail
    }


def get_primary_option(
    recommendation,
    supporting_items,
    confidence
):
    """
    Build the primary recommended option.
    """

    evidence_count = len(
        supporting_items
    )

    evidence_text = (
        f"{evidence_count} supporting record"
    )

    if evidence_count != 1:
        evidence_text += "s"

    confidence_fit = {
        "high": "Strong",
        "medium": "Moderate",
        "low": "Cautious"
    }.get(
        confidence,
        "Cautious"
    )

    options = {
        "KEEP": {
            "option_id": "keep",
            "label": "KEEP",
            "role": "Recommended",
            "benefit": (
                "Avoid unnecessary change while "
                "the retrieved evidence supports "
                "continued use."
            ),
            "risk": (
                "Support status could change later, "
                "so lifecycle information should "
                "continue to be monitored."
            )
        },

        "UPGRADE": {
            "option_id": "upgrade",
            "label": "UPGRADE",
            "role": "Recommended",
            "benefit": (
                "Move away from the lifecycle issue "
                "identified in the retrieved records."
            ),
            "risk": (
                "May require compatibility testing, "
                "deployment planning, and user change."
            )
        },

        "REPLACE": {
            "option_id": "replace",
            "label": "REPLACE",
            "role": "Recommended",
            "benefit": (
                "Move away from a product that the "
                "retrieved evidence indicates may no "
                "longer be reasonably supportable."
            ),
            "risk": (
                "Replacement may require more cost, "
                "planning, migration, and training."
            )
        },

        "INVESTIGATE": {
            "option_id": "investigate",
            "label": "INVESTIGATE",
            "role": "Recommended",
            "benefit": (
                "Gather missing information before "
                "making a higher-impact lifecycle "
                "decision."
            ),
            "risk": (
                "The final action is delayed while "
                "additional evidence is collected."
            )
        }
    }

    option = options[
        recommendation
    ].copy()

    option["evidence"] = (
        evidence_text
    )

    option["fit"] = (
        confidence_fit
    )

    option["is_primary"] = True

    return option


def build_alternatives(
    recommendation
):
    """
    Return two meaningful alternatives to the
    primary A5 recommendation.

    These alternatives are deterministic decision
    options rather than new AI-generated claims.
    """

    alternative_sets = {

        "UPGRADE": [
            {
                "option_id": (
                    "keep_temporarily"
                ),
                "label": (
                    "KEEP TEMPORARILY"
                ),
                "role": "Alternative",
                "benefit": (
                    "Avoid immediate operational "
                    "change while preparing an "
                    "upgrade plan."
                ),
                "risk": (
                    "Continues using the release "
                    "that BryghtCentral identified "
                    "as needing an upgrade."
                ),
                "evidence": (
                    "Conflicts with the primary "
                    "recommendation"
                ),
                "fit": "Lower"
            },
            {
                "option_id": "investigate",
                "label": "INVESTIGATE",
                "role": "Alternative",
                "benefit": (
                    "Confirm compatibility, target "
                    "version, and deployment needs "
                    "before changing systems."
                ),
                "risk": (
                    "Delays corrective action while "
                    "more information is collected."
                ),
                "evidence": (
                    "Useful when context is incomplete"
                ),
                "fit": "Conditional"
            }
        ],

        "KEEP": [
            {
                "option_id": "upgrade",
                "label": "UPGRADE",
                "role": "Alternative",
                "benefit": (
                    "Move proactively to a newer "
                    "release if operational goals "
                    "justify the change."
                ),
                "risk": (
                    "Introduces change even though "
                    "the retrieved evidence did not "
                    "require an upgrade."
                ),
                "evidence": (
                    "Not required by the primary "
                    "recommendation"
                ),
                "fit": "Conditional"
            },
            {
                "option_id": "investigate",
                "label": "INVESTIGATE",
                "role": "Alternative",
                "benefit": (
                    "Gather more lifecycle or "
                    "compatibility information before "
                    "committing to continued use."
                ),
                "risk": (
                    "Uses additional time even though "
                    "the current evidence supports "
                    "keeping the release."
                ),
                "evidence": (
                    "Useful when additional assurance "
                    "is desired"
                ),
                "fit": "Moderate"
            }
        ],

        "REPLACE": [
            {
                "option_id": "upgrade",
                "label": "UPGRADE",
                "role": "Alternative",
                "benefit": (
                    "Preserve the existing product "
                    "if a supported upgrade path can "
                    "be confirmed."
                ),
                "risk": (
                    "An upgrade path may not be "
                    "established by the retrieved "
                    "evidence."
                ),
                "evidence": (
                    "Requires additional upgrade-path "
                    "evidence"
                ),
                "fit": "Conditional"
            },
            {
                "option_id": "investigate",
                "label": "INVESTIGATE",
                "role": "Alternative",
                "benefit": (
                    "Confirm replacement requirements "
                    "and migration constraints before "
                    "making a major change."
                ),
                "risk": (
                    "Extends use of a product the "
                    "system identified as difficult "
                    "to support."
                ),
                "evidence": (
                    "Useful before committing to "
                    "replacement"
                ),
                "fit": "Moderate"
            }
        ],

        "INVESTIGATE": [
            {
                "option_id": (
                    "keep_temporarily"
                ),
                "label": (
                    "KEEP TEMPORARILY"
                ),
                "role": "Alternative",
                "benefit": (
                    "Maintain the current environment "
                    "while missing evidence is "
                    "collected."
                ),
                "risk": (
                    "The current release may have "
                    "unknown lifecycle risks."
                ),
                "evidence": (
                    "Evidence is currently incomplete"
                ),
                "fit": "Conditional"
            },
            {
                "option_id": "upgrade",
                "label": "UPGRADE",
                "role": "Alternative",
                "benefit": (
                    "Take proactive action if the "
                    "organization prefers reducing "
                    "potential lifecycle exposure."
                ),
                "risk": (
                    "The available evidence may not "
                    "yet justify the change."
                ),
                "evidence": (
                    "Requires stronger supporting "
                    "evidence"
                ),
                "fit": "Lower"
            }
        ]
    }

    alternatives = (
        alternative_sets[
            recommendation
        ]
    )

    for option in alternatives:
        option[
            "is_primary"
        ] = False

    return alternatives


def build_decision_support(
    intelligence_result
):
    """
    Convert one stored A5 IntelligenceResult
    into an A6 decision-support package.
    """

    if intelligence_result is None:

        return {
            "success": False,
            "error": (
                "No intelligence result was "
                "available for decision support."
            ),
            "data": None
        }

    recommendation = (
        str(
            intelligence_result
            .recommendation
            or ""
        )
        .strip()
        .upper()
    )

    confidence = (
        str(
            intelligence_result
            .confidence
            or ""
        )
        .strip()
        .lower()
    )

    if (
        recommendation
        not in VALID_RECOMMENDATIONS
    ):

        return {
            "success": False,
            "error": (
                "The stored recommendation "
                "is not valid for decision "
                "support."
            ),
            "data": None
        }

    if (
        confidence
        not in VALID_CONFIDENCE_LEVELS
    ):

        confidence = "low"

    rationale = parse_json_list(
        intelligence_result
        .rationale_json
    )

    supporting_items = (
        parse_json_list(
            intelligence_result
            .supporting_items_json
        )
    )

    limitations = parse_json_list(
        intelligence_result
        .limitations_json
    )

    source_record_ids = (
        parse_json_list(
            intelligence_result
            .source_record_ids_json
        )
    )

    primary_option = (
        get_primary_option(
            recommendation=(
                recommendation
            ),
            supporting_items=(
                supporting_items
            ),
            confidence=confidence
        )
    )

    alternatives = (
        build_alternatives(
            recommendation
        )
    )

    comparison_options = [
        primary_option,
        *alternatives
    ]

    confidence_info = (
        build_confidence_explanation(
            confidence=confidence,
            supporting_items=(
                supporting_items
            ),
            limitations=limitations
        )
    )

    return {
        "success": True,
        "error": None,
        "data": {
            "intelligence_result_id": (
                intelligence_result.id
            ),
            "user_request": (
                intelligence_result
                .user_request
            ),
            "summary": (
                intelligence_result
                .summary
            ),
            "recommendation": (
                recommendation
            ),
            "confidence": confidence,
            "confidence_info": (
                confidence_info
            ),
            "rationale": rationale,
            "supporting_items": (
                supporting_items
            ),
            "limitations": limitations,
            "source_record_ids": (
                source_record_ids
            ),
            "primary_option": (
                primary_option
            ),
            "alternatives": alternatives,
            "comparison_options": (
                comparison_options
            )
        }
    }