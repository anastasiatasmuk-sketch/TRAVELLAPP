
(function () {
    'use strict';

    function editRow(id) {
        const row = document.getElementById('row-' + id);
        if (!row) return;

        row.querySelectorAll('.view').forEach(function (el) {
            el.style.display = 'none';
        });
        row.querySelectorAll('.edit').forEach(function (el) {
            el.style.display = 'inline';
        });
    }

    function confirmDelete(destination) {
        return confirm('Are you sure you want to delete the trip to ' + destination + '?');
    }

    window.editRow = editRow;
    window.confirmDelete = confirmDelete;

    $(function () {
        $('.datepicker').datepicker({
            format: 'dd-mm-yyyy',
            autoclose: true,
            todayHighlight: true
        });
    });
})();