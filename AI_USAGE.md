# AI_USAGE.md

# AI Usage Report

## AI Tool(s) Used

- ChatGPT (OpenAI)

---

## Purpose of AI Usage

AI was used as a development assistant throughout the project. It was primarily used for:

- Understanding the assignment requirements
- Designing the Django project architecture
- Reviewing the database schema
- Explaining Django concepts
- Generating initial code implementations
- Improving code quality through refactoring
- Generating unit and API tests
- Reviewing the completed project for best practices
- Assisting with project documentation

---

## Prompts Used

Examples of prompts used during development include:

- Explain the assignment requirements and design an appropriate Django architecture.
- Design Django models for a box recommendation system.
- Implement a production-quality box recommendation algorithm.
- Generate Django REST Framework serializers and API views.
- Create unit tests and API tests.
- Review the project using Django best practices.
- Suggest improvements for maintainability and performance.

---

## AI Output Accepted

The following AI-generated outputs were accepted after review:

- Initial Django project architecture
- Database model structure
- Recommendation algorithm implementation
- Django REST Framework serializers
- API view implementation
- Unit test structure
- API test structure
- Documentation templates

---

## AI Output Modified

Several AI-generated outputs were modified before being included in the final project.

Examples include:

- Refactored the recommendation service to improve readability.
- Reduced repeated database queries by caching order items.
- Replaced older Django model constraints with `UniqueConstraint`.
- Improved serializer validation using `PrimaryKeyRelatedField`.
- Refined variable names for clarity.
- Updated serializers to explicitly define fields instead of using `fields = "__all__"` where appropriate.
- Improved code organization based on iterative reviews.

---

## AI Output Rejected

Some AI suggestions were intentionally not implemented.

Examples include:

- Refactoring the recommendation service to remove the `Order` model dependency. This was considered a better long-term architecture but was not adopted to keep the assignment focused and aligned with the existing implementation.
- Over-engineering the project into multiple Django apps, as the assignment scope did not require it.

---

## Mistakes Encountered

During development, the following issues were identified and corrected:

- Missing import for `APIClient` during API testing.
- Test file was accidentally overwritten, resulting in only three tests being discovered.
- Minor serializer validation improvements after initial implementation.
- Small code refactoring for readability and maintainability.

---

## Verification Process

The final implementation was verified by:

- Running Django migrations successfully.
- Performing manual testing through the Django Admin interface.
- Testing the API using Django REST Framework.
- Executing the complete automated test suite.

Final automated test result:

- 9 tests executed
- All tests passed successfully

---

## Human Contribution

Although AI assisted throughout development, all generated code was:

- Reviewed
- Understood
- Integrated manually
- Modified where necessary
- Tested before final submission

Final architectural decisions, debugging, testing, and project verification were performed manually.