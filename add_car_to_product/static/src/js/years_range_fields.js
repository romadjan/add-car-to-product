/** @odoo-module **/

import { registry } from "@web/core/registry";
import { Component } from "@odoo/owl";
import { standardFieldProps } from "@web/views/fields/standard_field_props";

export class YearsRangeField extends Component {
    static template = "add_car_to_product.YearsRangeField";
    static props = {
        ...standardFieldProps,
        options: { type: Object, optional: true },
    };

    get relatedFieldName() {
        return this.props.options?.related_field;
    }

    get yearFromValue() {
        return this.props.record.data[this.props.name];
    }

    get yearToValue() {
        return this.props.record.data[this.relatedFieldName];
    }

    onYearFromChange(ev) {
        const value = ev.target.value ? parseInt(ev.target.value, 10) : false;
        this.props.record.update({ [this.props.name]: value });
    }

    onYearToChange(ev) {
        const value = ev.target.value ? parseInt(ev.target.value, 10) : false;
        this.props.record.update({ [this.relatedFieldName]: value });
    }
}

export const yearsRangeField = {
    component: YearsRangeField,
    supportedTypes: ["integer"],
    extractProps: ({ attrs, options }) => {
        return {
            options: options || {},
        };
    },
};

registry.category("fields").add("years_range", yearsRangeField);