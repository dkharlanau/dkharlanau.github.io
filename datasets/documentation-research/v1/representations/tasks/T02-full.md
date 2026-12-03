# COM-RETURNS — Return review window

This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.

## Purpose

Help a support agent decide whether a return can enter the ordinary review process for the example sales channel.

## Declared contract

Domain: commerce

Scope: market=DE; environment=production; release=2026.1

Rule: age_days <= 30 days | match: RETURN_REVIEW_ALLOWED | otherwise: RETURN_WINDOW_EXPIRED

Exception: special_contract = true | result: MANUAL_REVIEW

Dependencies: none

Owner: Commerce policy owner

Source: POL-COM-RETURNS | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

## Reasoning

The age boundary includes day thirty. A special customer agreement requires a separate review because the generic window does not describe its terms. Eligibility for review is not a promise to issue a refund.

## Worked example

A request received after twelve days can be reviewed. Day thirty is still inside the window. Day thirty-one is outside it unless an authorized agreement is checked.

## Limits and open questions

The example does not calculate age from timestamps or interpret local consumer law. Product condition, fraud checks, refund amounts, and final approval remain outside the model.

The rule and all values in this document are synthetic. Discuss an unclear case with the named owner before adapting it.
