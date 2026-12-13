import json
import os
import boto3

sns = boto3.client("sns")

COOLING_EVENTS = {
    "EMERGENCY COOLING ACTIVATED",
    "EMERGENCY COOLING DEACTIVATED",
    "AUTOMATIC COOLING COMPLETED"
}

SYSTEM_EVENTS = COOLING_EVENTS | {
    "EMERGENCY SHUTDOWN ACTIVATED"
}

ALLOWED_ALERTS = SYSTEM_EVENTS | {
    "FIRE RISK DETECTED",
    "PREDICTED EQUIPMENT FAILURE",
    "COOLING SYSTEM FAILURE"
}


def lambda_handler(event, context):

    try:
        # Read the incoming alert
        body = event.get("body", event)

        if isinstance(body, str):
            body = json.loads(body)

        if not isinstance(body, dict):
            raise ValueError("Invalid alert format")

        rack = body.get("rack_id")
        alert_type = body.get("alert_type")
        severity = body.get("severity")

        # Validate the alert type
        if alert_type not in ALLOWED_ALERTS:
            raise ValueError("Alert type not permitted")

        # Validate the rack or system ID
        if alert_type in SYSTEM_EVENTS:
            if rack != "system":
                raise ValueError("Invalid system alert ID")
        else:
            if not isinstance(rack, str) or not rack.startswith("rack_"):
                raise ValueError("Invalid rack ID")

        # Validate severity
        if alert_type == "EMERGENCY COOLING ACTIVATED":
            if severity != "HIGH":
                raise ValueError("Invalid cooling severity")

        elif alert_type in {
            "EMERGENCY COOLING DEACTIVATED",
            "AUTOMATIC COOLING COMPLETED"
        }:
            if severity != "INFO":
                raise ValueError("Invalid cooling severity")

        elif severity not in ("HIGH", "CRITICAL"):
            raise ValueError("Invalid severity")

        # Format vibration reading
        vibration = body.get("vibration")

        vibration_display = (
            format(vibration, ".2f")
            if isinstance(vibration, (int, float))
            else "Unavailable"
        )

        subject = "Smart Data Centre - Critical Alert"

        # Emergency shutdown notification
        if alert_type == "EMERGENCY SHUTDOWN ACTIVATED":

            trigger = body.get("trigger", "UNKNOWN")

            message = (
                "SMART DATA CENTRE - EMERGENCY SHUTDOWN\n\n"
                "Scope: All five racks\n"
                f"Alert: {alert_type}\n"
                f"Severity: {severity}\n"
                f"Activation Method: {trigger}\n"
            )

            if trigger == "AUTOMATIC":
                message += (
                    f"Source Rack: {body.get('source_rack', 'Unknown')}\n"
                    f"Temperature: {body.get('temperature', 'Unavailable')}\n"
                    f"Vibration: {vibration_display}\n"
                    f"Smoke Level: {body.get('smoke_level', 'Unavailable')}\n"
                    f"Airflow: {body.get('airflow', 'Unavailable')}\n"
                )

            message += f"Timestamp: {body.get('timestamp')}\n"

        # Emergency cooling notifications
        elif alert_type in COOLING_EVENTS:

            trigger = body.get("trigger", "UNKNOWN")

            if trigger not in ("MANUAL", "AUTOMATIC"):
                raise ValueError("Invalid cooling activation method")

            subject = "Smart Data Centre - Cooling Update"

            message = (
                "SMART DATA CENTRE - COOLING SYSTEM UPDATE\n\n"
                "Scope: All five racks\n"
                f"Event: {alert_type}\n"
                f"Severity: {severity}\n"
                f"Activation Method: {trigger}\n"
            )

            if body.get("source_rack"):
                message += (
                    f"Source Rack: {body.get('source_rack')}\n"
                )

            if body.get("duration_seconds") is not None:
                message += (
                    f"Cooling Duration: "
                    f"{body.get('duration_seconds')} seconds\n"
                )

            message += f"Timestamp: {body.get('timestamp')}\n"

        # Existing critical rack alerts
        else:

            message = (
                "SMART DATA CENTRE - CRITICAL ALERT\n\n"
                f"Rack: {rack}\n"
                f"Alert: {alert_type}\n"
                f"Severity: {severity}\n"
                f"Temperature: {body.get('temperature')}\n"
                f"Vibration: {vibration_display}\n"
                f"Smoke Level: {body.get('smoke_level')}\n"
                f"Airflow: {body.get('airflow')}\n"
                f"Timestamp: {body.get('timestamp')}\n"
            )

        # Publish to Amazon SNS
        response = sns.publish(
            TopicArn=os.environ["SNS_TOPIC_ARN"],
            Subject=subject,
            Message=message
        )

        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Alert published successfully",
                "messageId": response["MessageId"]
            })
        }

    except (ValueError, KeyError, json.JSONDecodeError) as error:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": str(error)})
        }

    except Exception:
        print("Alert processing failed")
        return {
            "statusCode": 500,
            "body": json.dumps({
                "error": "Internal server error"
            })
        }